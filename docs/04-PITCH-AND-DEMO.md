# Pitch and demo

## 7-minute structure (all six speak)
| Min | Beat | Speaker |
|---|---|---|
| 0:00-0:45 | **Hook**: one real local disaster, how late the warning came, what 30 extra minutes would have changed | L |
| 0:45-1:30 | Problem and gap: why existing warnings are not hyperlocal | L |
| 1:30-2:30 | Solution overview + architecture (one diagram) | A3 |
| 2:30-4:30 | **Live demo** (script below) | H operates, V + A1 narrate |
| 4:30-5:15 | The AI: models, baseline comparison, SHAP, honest metrics | A1 |
| 5:15-5:45 | Landslide and geospatial / routing | A2 |
| 5:45-6:30 | Hardware, cost per node, rollout plan | V |
| 6:30-7:00 | Impact, roadmap, close (end on the human outcome) | L |

## Demo script (2 minutes, rehearse until boring)
1. Dashboard calm: all nodes green, live readings ticking.
2. Trigger rain/water rise (real node in a bucket/tray + simulator for the rest).
3. Level climbs → risk turns **High**; SHAP panel shows *why* (rate of rise + rainfall).
4. Phone gets the alert (Marathi/English text, what to do).
5. Map shows high-risk zones and the **recommended safe route to the shelter**.
6. Press "Generate situation report": the AI writes the summary for responders.
7. Pull the network cable: dashboard shows "offline", node buffers, recovers: *proves resilience*.
Keep a second, shorter variant (60 s) if time is cut.

## Claims discipline
Every number on a slide (stats, accuracy, lead time, cost, range) has a source or a test log in the repo. If we can't prove it, we phrase it as a goal.

## Q&A bank (each member owns 2-3: assign names here)
1. How accurate is it? *(time-split metrics, PR-AUC, lead time, vs baseline; state data limits)* 
2. Is the training data real? *(public historical + labelled synthetic; what each contributes)*
3. How do you avoid false alarms and missed events? *(thresholds, hysteresis, trade-off, human in the loop)*
4. Can a ₹-class tilt sensor really predict landslides? *(No: it detects movement/anomaly; susceptibility + rainfall + moisture drive risk; professional monitoring is the next tier)*
5. How is this different from IMD/NDMA/existing apps? *(hyperlocal sensing + explainability + complements, not replaces)*
6. What does one node cost and how long does it last? *(BOM, measured runtime, solar)*
7. What if the network is down in a disaster? *(LoRa to gateway, local buffering, SMS/offline fallback roadmap)*
8. How does it scale to 1,000 nodes? *(MQTT, PostGIS indexes, horizontal API, partitioning)*
9. Security and privacy? *(MQTT auth/TLS, no personal data stored for alerts beyond opt-in location)*
10. Why XGBoost and not only deep learning? *(small tabular data, explainability, we benchmarked LSTM too)*
11. How would you deploy this in a real village/ghat? *(site survey, local body partnership, maintenance plan, cost)*
12. What are the limitations? *(answer fully and calmly; this is a strength)*
13. What is the business/sustainability model? *(municipal/NDRF-district integration, per-node subscription, grants)*
14. What did each of you build? *(everyone must answer concretely, in 20 seconds)*

## Rehearsal protocol
5 full run-throughs: (1) read-through, (2) timed, (3) in front of seniors, (4) with deliberately sabotaged demo (Wi-Fi off), (5) final, recorded. Review the recording for filler words, pace and who blocks the screen.
