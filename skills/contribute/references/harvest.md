# Harvest: find what a project can send back

Used by `contribute` in harvest mode. `<project>` is the current project, `<tmp>` the KahnClaude working copy (current
`main`). All comparisons are against `<tmp>`, never the installed plugin cache, which may be older.

### 1. What a project can hold

Projects no longer hold copies of KahnClaude: the plugin is installed at user level. What a project can hold:

- **Project copies of plugin skills**: `.claude/skills/<name>/` or `.agents/skills/<name>/` where `<name>` is a skill in
  `<tmp>/skills/` (made by `/kahnclaude:fix-skill` as a project-level fix, or left over from a copy-based install).
- **Project hooks** with the name of a plugin hook: `.claude/hooks/<name>.py`.
- **Old KahnClaude agents** left from a copy-based install: their instructions now live in skills (`test-writer` →
  `skills/test/SKILL.md`, `documenter` → `skills/document/references/documenter.md`); the other agents, `code-reviewer`
  included, were retired.
- **Project-own components**: anything else in those folders. Candidates for porting.

**Baseline.** If `<project>/.agents/.kahnclaude` or `<project>/.claude/.kahnclaude` exists (a copy-based install that
`/kahnclaude:setup-claude-user` has not cleaned up yet), its `commit` is the **baseline**: the KahnClaude version that
was copied. Old paths map as `.agents/skills/<name>/` (v2) or `.claude/skills/<name>/` (v1) → `skills/<name>/`,
`.claude/hooks/<name>.py` → `hooks/<name>.py`. Renamed skills: `kc-fix-agent-skill` → `fix-skill`,
`kc-generate-agents-md` → `init`, `kc-create-project` → `new-project`, `kc-install` → `setup-claude`,
`kc-create-agent-skill` → `create-skill`. Without a manifest there is no baseline: compare two-way.

### 2. Enumerate project components

Scan `<project>/.claude/skills/`, `<project>/.agents/skills/`, `<project>/.claude/agents/` and
`<project>/.claude/hooks/`. If `.claude/skills` is a symlink or junction to `.agents/skills`, scan only
`.agents/skills`. Skip `kc-update`, `link-skills` and `link_skills.py` (retired).

For each file, determine the **mirror path** in `<tmp>` (`skills/`, `hooks/`, using the mappings above).

### 3. Classify files

Use a Python script to compare all files efficiently. **Always normalize line endings (CRLF → LF) before any
comparison.**

For each file, compute (normalized):
  - The **baseline version**: `git -C <tmp> show <baseline>:<old-path>`, if there is a baseline
  - The **project version**: the file in `<project>`
  - The **framework version**: the mirror file in `<tmp>`

**A. Files with a mirror in KahnClaude:**
  - Project == framework → skip
  - With a baseline: project == baseline → no project-side change, skip; framework == baseline → **straightforward**
    candidate; otherwise **needs merge** (both changed)
  - Without a baseline: **needs review** (two-way diff; the user judges which side is newer)
  - Mirror removed from KahnClaude (e.g. a retired stack agent) → note separately for a judgment call

  The **target for integration is always the current framework version**.

**B. Files without a mirror**: project-own components, candidates for porting.

### 4. Show summary

Present a two-section summary:

**Modified files (exist in both):**
List each candidate with:
- File path
- A one-line description of what changed (inferred from the diff)
- Status: `straightforward`, `needs merge` or `needs review`

**New files (project-only):**
List each file not found in KahnClaude, grouped by type (skills / agents / hooks).

If there are no candidates in either bucket, report "Nothing to send back: no project-side changes found." and stop
(contribute then skips to clean-up).

### 5. Review modified files (interview mode)

**Before showing any diffs**, if there are multiple candidates, ask:

> "Found N files to review. Go through them one at a time, or integrate all? (one-by-one / all)"

If the user says **all**: integrate every straightforward candidate automatically (skip `needs merge` and `needs review`
cases — those still need per-file review). Then move to Step 6.

If the user says **one-by-one** (or for all three-way cases):

For each file, show **only**:
1. A brief summary of what changed (1–3 sentences)
2. The **project delta** (diff: baseline → project, or framework → project without a baseline)

Then ask:

> "Integrate into KahnClaude? (y/n)"
>
> Note: integrate only if the change is **generic and not project- or tech-stack-specific**.

Do NOT show the full current framework file unless the user asks. For three-way cases, also describe the framework delta
briefly and ask the user to confirm the proposed merge before writing.

If approved, produce the merged result by applying the project delta to the **current framework version**.

### 6. Review new files

For each new file (bucket B), show its full content and ask:

> "Port `<file>` to KahnClaude? (y/n)"

Group by type so the user can batch-approve a whole category (e.g., "Port all 3 new agents? (y/n)").

Strip project-specific content (names, paths, stack assumptions) and show what was removed. A ported skill also gets an
entry in the `skills` array of `.claude-plugin/plugin.json`.

### 7. Apply changes

For each approved file:

- **Modified file**: write the integrated result to the mirror path in `<tmp>`. If a three-way merge was needed, apply
  the user-confirmed result.
- **New file**: copy to `<tmp>/skills/<name>/` (a project agent becomes a skill, see `CONTRIBUTING.md`) or
  `hooks/<name>.py` (wiring a hook in `hooks/hooks.json`).

Do NOT modify `inspiration/`, `AGENTS.md`, `CLAUDE.md`, or any non-component files.

Then return to `contribute` step 4 (checks, PR grouping, review).

## Notes

- Never overwrite KahnClaude files without showing the diff and getting confirmation
- Generic improvements (better prompts, new steps, clearer instructions) are good harvest targets
- Project-specific content (project names, tech-stack assumptions, local conventions) should be skipped
- If unsure whether a change is generic, show it to the user and let them decide
- Do not delete KahnClaude files even if they were deleted in the project
