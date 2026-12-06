# Lab 9 — deployment evidence

| Item | Evidence (link / screenshot / command output) |
|---|---|
| `docker compose up --build` works on a teammate's laptop | Built and started cleanly from a fresh clone on teammate's Windows (WSL 2) machine: `Image study-assistant-api:0.9 Built`, `Image study-assistant-ui:0.9 Built`, both containers started without errors. |
| `docker compose ps` shows api healthy | `assistant_core_lab-api-1` status: `Up (healthy)` on `0.0.0.0:8000->8000/tcp` (passes `/health` check); `assistant_core_lab-ui-1` status: `Up` on `0.0.0.0:8501->8501/tcp`. |
| UI answers a question inside containers | Verified on `http://localhost:8501` — sent `"hello"` in FIT Study Assistant UI and received response `"Hello! I can help with offices, fees and rules."`. |
| CI green on the last PR | All GitHub Actions checks (`test` and `docker`) passed green on the merge PR to `main`. |
| image tags used for this release (e.g. 0.9) | `study-assistant-api:0.9`, `study-assistant-ui:0.9` (Git release tag: `v0.9-deploy`) |
| where the secrets live (not in the repo!) | Stored locally in `.env` on each developer's machine (excluded from Git via `.gitignore` and from Docker images via `.dockerignore`, injected at runtime via `env_file: .env`); CI secrets stored in GitHub Repository Settings → Secrets and variables → Actions. |
| (if deployed) public / staging URL | N/A (local Docker Compose deployment only) |