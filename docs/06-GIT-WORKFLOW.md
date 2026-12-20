# Git workflow (keep it simple, keep `main` demo-ready)

- Branches: `main` (always demoable, protected) ← `develop` (integration) ← `feat/<area>-<short-name>` (e.g. `feat/ml-flood-xgboost`, `feat/hw-flood-pcb-v1`)
- Small PRs into `develop`; at least **1 review** from a teammate; CI must pass. Merge `develop → main` only on gate days after the full stack runs.
- Commit style: `area: what changed` (e.g. `backend: dedupe readings by (node_id, ts)`)
- **Never commit:** `.env`, secrets, raw datasets, model blobs, firmware `config.h`. Track dataset *metadata* in `ml/data/DATASETS.md`.
- CAD/PCB: commit source (`.kicad_*`, exported `.step/.stl`, Gerbers per release). Fusion 360 `.f3d` files are binary: put a dated export in `hardware/cad/fusion360-exports/` and **don't edit the same part simultaneously**. Tag hardware releases: `hw-flood-pcb-v1`.
- Releases: tag gate milestones `g1`, `g2`, `g3`, `demo-final`.
- Hotfixes during demo week go straight to `fix/*` → `develop` → `main`, tested on the demo laptop.
