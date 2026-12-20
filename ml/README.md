# ML workspace
- `src/flood` (A1): features → baseline vs XGBoost vs LSTM; `src/heatwave` (A1); `src/landslide` (A2); `src/explain` (SHAP export).
- Rules: time-based splits only; no raw data in git; log datasets in `data/DATASETS.md`; every model gets a model card in `reports/` (data, metrics vs `rules-v0`, limits).
- Export contract: a model file + `feature_list.json` + `predict(features) -> {score, level, shap}` that `backend/app/ml/` loads.
