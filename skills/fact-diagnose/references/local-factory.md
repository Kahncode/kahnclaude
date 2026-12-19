# A factory on this machine

For a person who runs fact themselves (`fact dev`). A link to `localhost` or `127.0.0.1` is read from the API at `http://127.0.0.1:8000` with the `local-token` of its data folder (`~/.fact`, else `FACT_DATA_DIR` or `--data-dir`). For an issue URL, a run id or a task key, which name no factory, add `--api http://127.0.0.1:8000` or set `FACT_API_URL`.

The script then also prints the warning and error lines the factory's processes logged for the run. When the API does not answer, the factory is not running: say so and read the files.

Still read only: never write to the data folder or its database, and never stop, restart or upgrade the factory. Those are the person's to do.

| What | Where |
| --- | --- |
| A step's files | `~/.fact/step-logs/<run id>/<stage>/<attempt>/`: `output.log`, `events.jsonl`, `transcript.jsonl`, `prompt.md` |
| The processes' logs | `~/.fact/run/`: `api.log`, `task-sync.log`, `fact-dev.log`, `worker-<generation>-<sha>-control.log` and `-runner.log`. Lines about a run carry `run_id=<id>` |
| Why no task starts | `GET /api/v1/scheduler/preview`, `fact scheduler status` |
| Whether a worker still serves the run's `worker_version` | `fact versions` |
| A run where nothing moves | `temporal workflow describe -w <workflow_id>` (pending activities, last failure), `temporal workflow show -w <workflow_id>` (`WorkflowTaskFailed`) |
| A run's sandbox | `docker ps --filter name=fact-run-<run id>` |
