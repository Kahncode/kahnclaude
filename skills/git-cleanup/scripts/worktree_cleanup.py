#!/usr/bin/env python3
"""
Remove the git worktrees and local branches whose work is done.

Run from any checkout of the repository: `python3 worktree_cleanup.py` (`--dry-run` to only list).

A worktree goes when it has no uncommitted changes and its work is done: its branch's latest PR is merged or
closed, its upstream is gone, or it has no commit `the default branch lacks (`git cherry`); a detached worktree when its
commit is on the default branch. Its branch goes with it. A local branch without a worktree goes on the same terms.
Folders under `.claude/worktrees/` git no longer knows (left by a removal Windows file locks stopped) are deleted.
Never touched: the main checkout, the current branch, a branch with an open PR or with commits found nowhere else,
and any worktree outside `.claude/worktrees/` (another tool's).
"""

import argparse
import json
import os
import shutil
import stat
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path



@dataclass
class Worktree:
    path: Path
    branch: str | None  # None when detached
    head: str
    locked: bool


def run_git(*args: str, cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=False)  # noqa: S603, S607


def git(*args: str, cwd: Path | None = None) -> str:
    result = run_git(*args, cwd=cwd)
    if result.returncode != 0:
        msg = f"git {' '.join(args)} failed: {result.stderr.strip()}"
        raise RuntimeError(msg)
    return result.stdout


def default_branch(root: Path) -> str:
    """`origin/<default branch>`, as `origin/HEAD` names it, else `origin/main`."""
    result = run_git("symbolic-ref", "--short", "refs/remotes/origin/HEAD", cwd=root)
    return result.stdout.strip() if result.returncode == 0 else "origin/main"


def repo_root() -> Path:
    common = Path(git("rev-parse", "--path-format=absolute", "--git-common-dir").strip())
    return common.parent


def worktrees(root: Path) -> list[Worktree]:
    found: list[Worktree] = []
    for block in git("worktree", "list", "--porcelain", cwd=root).strip().split("\n\n"):
        fields = dict([*line.split(" ", 1), ""][:2] for line in block.splitlines())
        branch = fields.get("branch", "").removeprefix("refs/heads/") or None
        found.append(Worktree(Path(fields["worktree"]), branch, fields.get("HEAD", ""), "locked" in fields))
    return found


def pr_states(root: Path) -> dict[str, str]:
    """Each head branch's latest PR state (OPEN, MERGED, CLOSED); empty without `gh`."""
    if shutil.which("gh") is None:
        print("gh not found: PR states unknown, judging by git alone")
        return {}
    cmd = ["gh", "pr", "list", "--state", "all", "--limit", "500", "--json", "headRefName,state,number"]
    result = subprocess.run(cmd, cwd=root, capture_output=True, text=True, check=False)  # noqa: S603
    if result.returncode != 0:
        print(f"gh pr list failed, judging by git alone: {result.stderr.strip()}")
        return {}
    states: dict[str, str] = {}
    for pr in sorted(json.loads(result.stdout), key=lambda pr: pr["number"]):
        states[pr["headRefName"]] = pr["state"]
    return states


def gone_upstreams(root: Path) -> set[str]:
    out = git("for-each-ref", "--format=%(refname:short) %(upstream:track)", "refs/heads", cwd=root)
    return {line.split(" ", 1)[0] for line in out.splitlines() if line.endswith("[gone]")}


def branch_done(root: Path, branch: str, prs: dict[str, str], gone: set[str]) -> str | None:
    """Why the branch's work is done, or None to keep it."""
    state = prs.get(branch)
    if state == "OPEN":
        return None
    if state in {"MERGED", "CLOSED"}:
        return f"PR {state.lower()}"
    if branch in gone:
        return "upstream gone"
    main = default_branch(root)
    unique = [line for line in git("cherry", main, branch, cwd=root).splitlines() if line.startswith("+")]
    return None if unique else f"nothing {main} lacks"


def worktree_done(root: Path, wt: Worktree, prs: dict[str, str], gone: set[str]) -> str | None:
    if wt.locked or not wt.path.exists():
        return None
    if git("status", "--porcelain", cwd=wt.path).strip():
        return None
    if wt.branch is None:
        main = default_branch(root)
        on_main = run_git("merge-base", "--is-ancestor", wt.head, main, cwd=root)
        return f"detached on {main}" if on_main.returncode == 0 else None
    return branch_done(root, wt.branch, prs, gone)


def force_rmtree(path: Path) -> None:
    def make_writable(func, target, _exc) -> None:  # noqa: ANN001
        Path(target).chmod(stat.S_IWRITE)
        func(target)

    handler = "onexc" if sys.version_info >= (3, 12) else "onerror"
    shutil.rmtree(path, **{handler: make_writable})


def remove_worktree(root: Path, wt: Worktree) -> bool:
    run_git("worktree", "remove", "--force", str(wt.path), cwd=root)
    if wt.path.exists():  # git leaves what it cannot delete: locked files, the .claude junctions
        try:
            force_rmtree(wt.path)
        except OSError as exc:
            print(f"  could not delete {wt.path} ({exc}); close what holds it and run again")
            return False
    git("worktree", "prune", cwd=root)
    return True


def orphan_folders(root: Path, known: list[Worktree]) -> list[Path]:
    folder = root / ".claude" / "worktrees"
    if not folder.is_dir():
        return []
    registered = {os.path.normcase(wt.path.resolve()) for wt in known}
    return [p for p in folder.iterdir() if p.is_dir() and os.path.normcase(p.resolve()) not in registered]


def protected(wt: Worktree, root: Path) -> bool:
    """The main checkout, and every worktree this repository's convention does not own."""
    return not wt.path.resolve().is_relative_to(root.resolve() / ".claude" / "worktrees")


def clean_worktrees(root: Path, prs: dict[str, str], gone: set[str], *, dry_run: bool) -> list[str]:
    """Remove the done worktrees; return the branches they had checked out."""
    freed: list[str] = []
    for wt in worktrees(root):
        if protected(wt, root):
            continue
        reason = worktree_done(root, wt, prs, gone)
        label = wt.branch or f"detached {wt.head[:7]}"
        if reason is None:
            print(f"keep    {wt.path}  [{label}]")
            continue
        print(f"remove  {wt.path}  [{label}]: {reason}")
        if not dry_run and remove_worktree(root, wt) and wt.branch:
            freed.append(wt.branch)
    return freed


def clean_branches(root: Path, freed: list[str], prs: dict[str, str], gone: set[str], *, dry_run: bool) -> None:
    current = git("branch", "--show-current", cwd=root).strip()
    checked_out = {wt.branch for wt in worktrees(root)}
    for branch in git("for-each-ref", "--format=%(refname:short)", "refs/heads", cwd=root).split():
        if branch in {current, default_branch(root).removeprefix("origin/")} or (branch in checked_out and branch not in freed):
            continue
        reason = "its worktree was removed" if branch in freed else branch_done(root, branch, prs, gone)
        if reason is None:
            continue
        print(f"delete  branch {branch}: {reason}")
        if not dry_run:
            git("branch", "-D", branch, cwd=root)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="list what would go, change nothing")
    args = parser.parse_args()
    root = repo_root()
    git("fetch", "--prune", "origin", cwd=root)
    if not args.dry_run:
        git("worktree", "prune", cwd=root)
    prs, gone = pr_states(root), gone_upstreams(root)
    freed = clean_worktrees(root, prs, gone, dry_run=args.dry_run)
    clean_branches(root, freed, prs, gone, dry_run=args.dry_run)
    for folder in orphan_folders(root, worktrees(root)):
        print(f"delete  {folder}: not a worktree")
        if not args.dry_run:
            force_rmtree(folder)
    print("dry run: nothing changed" if args.dry_run else "done")


if __name__ == "__main__":
    main()
