# Master Plan: how AEGIS wins

> Replace the generic criteria in section 2 with the **official DIPEX rubric** the day you get it. Everything else follows from it.

## 1. Winning thesis
State-level judges see many "AI + IoT dashboard" projects. We win by being the team that:
1. **Has a working end-to-end system on stage**: real sensor → real prediction → real alert. Not slides.
2. **Is honest and rigorous**: time-split evaluation, baseline comparison, explainability (SHAP), stated limits. Judges trust teams that know their own weaknesses.
3. **Is local**: one real case study (suggestion: Godavari/Gangapur dam release scenarios around Nashik, plus a Western Ghats slope; verify with public records) beats a generic "India floods" story.
4. **Is deployable**: per-node cost, solar power, enclosure, LoRa range story, a rollout plan for a village / ghat section.
5. **Is hardware-credible**: custom PCB + IP-rated enclosure (our edge over software-only teams).

## 2. Judging criteria mapping (generic, replace with official)
| Likely criterion | Our proof |
|---|---|
| Problem relevance / impact | Local case study, real events, lead-time argument |
| Innovation | Multi-hazard on one platform, explainable risk, emergency routing, auto situation reports |
| Technical depth | Custom PCB, LoRa+MQTT, XGBoost vs LSTM vs rules benchmark, SHAP, PostGIS |
| Working prototype | Live node + simulator-backed scenarios, 48 h soak test log |
| Feasibility / cost / scalability | BOM per node, rollout plan, cost per village |
| Presentation | 7-min pitch, all 6 members speak, rehearsed Q&A |

## 3. Scope tiers (protect the demo)
- **Tier 1: MUST work on stage (hero path).** Flood node → backend → flood risk (rules + ML) → dashboard map → phone alert → AI situation report.
- **Tier 2: SHOULD.** Landslide module (soil moisture + tilt + rain + terrain susceptibility), SHAP panel, emergency route to nearest shelter.
- **Tier 3: NICE.** Heatwave module (mostly weather-API + one node), LoRa link, multilingual alerts (English/Marathi/Hindi), historical analysis page.

Rule: **Tier 1 first, fully polished, before Tier 2 starts consuming time.** Three half-working modules lose to one flawless module plus two credible ones.

## 4. Honest-engineering commitments (these win Q&A)
- Low-cost tilt/soil sensors **demonstrate** movement detection; they do not replace professional geotechnical monitoring. Say it first, before a judge does.
- Training data = public historical data + clearly labelled synthetic augmentation. Never present synthetic accuracy as real-world accuracy.
- Evaluate with **time-based splits** (no random shuffles on time series), report precision/recall/PR-AUC and **lead time**, compare against the rule baseline.
- Alerts trade false alarms vs misses: we expose the threshold and explain the choice.
- Our system **complements** official IMD/NDMA warnings with hyperlocal sensing; it doesn't replace them.

## 5. Data sources to evaluate (verify access and licence in week 1)
Open-Meteo (forecast + historical weather, and a flood/river-discharge API), NASA POWER, India-WRIS / CWC gauge data, NASA Global Landslide Catalog, Bhuvan/ISRO and GSI landslide material, SRTM/Copernicus DEM for slope, OpenStreetMap for roads/shelters. Log every dataset in `ml/data/DATASETS.md` (source, licence, date pulled).

## 6. Top risks and pre-emptive answers
| Risk | Prevention |
|---|---|
| Hardware parts arrive late | Order **in week 0**; breadboard on dev boards first; buy 2x critical parts |
| No real labelled disaster data | Hindcast on public events + synthetic stress scenarios, labelled; case study on a real event |
| Scope creep (3 modules + routes + reports) | Tier system + feature freeze end of week 6 |
| Demo-day Wi-Fi/power failure | Own router/hotspot, offline demo dataset, simulator mode, backup video |
| Single point of failure (one person owns a skill) | Buddy per workstream (see assignments) |
| Integration hell in last week | Weekly integration day from week 2, gates G1-G3 |
| Overpromising | Claims list reviewed by Leader before every presentation |
