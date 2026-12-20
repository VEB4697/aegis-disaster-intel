# Troubleshooting playbook

Rule of engineering: **change one thing, test, log it.** Write the fix in this file so it never costs us twice.

## Hardware / firmware
| Symptom | Likely cause | Fix |
|---|---|---|
| ESP32 resets randomly when Wi-Fi starts | Brownout: weak supply/cable | 470-1000 µF cap near ESP32, ≥1 A regulator, short thick wires, check battery under load |
| `analogRead` returns garbage with Wi-Fi on | ADC2 pins are unusable while Wi-Fi is active | Use ADC1 pins (GPIO32-39) |
| Ultrasonic reads 0 / jumps around | Inside blind zone, foam/ripples, echo spikes, 5 V echo into 3.3 V pin | Mount ≥30 cm above max level, median of N samples, level-shift/divide the echo line |
| Water level drifts over days | Temperature affects speed of sound | Temperature-compensate using the heat sensor; re-baseline procedure |
| Soil moisture sensor reads inconsistently | Uncalibrated, corrosion (resistive type), air gaps | Capacitive sensor, calibrate dry/wet **in that soil**, seal electronics, good soil contact |
| Tilt sensor drifts | MPU6050 gyro/temp drift, loose mount | Use accelerometer angle with filtering, rigid mount, warm-up, alert on **rate of change** not raw angle |
| I2C device not found | Wiring, pull-ups, address clash | Scan bus, 4.7 kΩ pull-ups, short wires, check 3.3 V |
| LoRa has tiny range | Antenna, wrong band, SPI wiring, SF settings | Proper antenna, matching band (India 865-867 MHz: verify module), line of sight, raise SF, check `RST/DIO0` pins |
| Node dies overnight | Sleep current too high / panel too small | Measure with a power meter, deep sleep, size panel and battery from measured mAh |
| Water ingress | Cable glands/printed layers | Cable glands, gasket, conformal coat PCB, print ASA/PETG with more perimeters, silica sachet, **test in a bucket for 24 h** |
| PCB won't work after fab | Pinout/footprint error | Always breadboard the circuit first; ERC/DRC clean; order 5 boards; keep jumper-wire rework notes |

## ML
| Symptom | Likely cause | Fix |
|---|---|---|
| Amazing accuracy, useless in reality | **Leakage** (random split on time series, future features) | Time-based split; compute features only from the past; check feature timestamps |
| Always predicts "Low" | Class imbalance | PR-AUC/recall, class weights, event-based windows, threshold tuning |
| Not enough disaster labels | Real events are rare | Hindcast on documented events, rainfall-threshold labels, **labelled** synthetic scenarios; be explicit in the report |
| LSTM worse than XGBoost | Small data | Expected: report both honestly, keep LSTM for water-level forecasting |
| Model fails in production | Feature missing/NaN, sensor outage | Validate inputs; fall back to `rules-v0`; show `engine` in the UI |
| Too many false alarms | Threshold too low | Hysteresis + require persistence + explain threshold trade-off |

## Backend / infra
| Symptom | Likely cause | Fix |
|---|---|---|
| Dashboard shows nothing | CORS/proxy/API down | Check `/health`, Vite proxy, browser network tab |
| Map tiles are grey / broken layout | Leaflet CSS not imported or no internet for tiles | Import `leaflet/dist/leaflet.css`; for offline demo cache tiles or use a plain-polygon fallback |
| Duplicate/missing readings | MQTT redelivery, clock skew | Idempotent insert, UTC everywhere, server-side receive time as fallback |
| MQTT silently disconnects | No reconnect/keepalive | Reconnect with backoff, LWT status topic, log connect/disconnect |
| `docker compose up` fails | Port in use, missing `.env`, PostGIS init error | `docker compose logs`, free ports, `down -v` to re-run `init.sql` |
| Works on my laptop only | Hidden local state | CI builds from scratch; one-command run in README |

## Demo day
| Failure | Plan B |
|---|---|
| Venue Wi-Fi blocked | Own router/phone hotspot; everything on a local network; no cloud dependency |
| Sensor/node dies | Spare node (flashed); else `sim_nodes.py` scenario plays the same story |
| Laptop crash | Second laptop with the stack pre-running; backup video; offline dataset in `demo/offline-dataset/` |
| Power cut | Power bank for node + laptop battery + extension cord and spare plug strip |
| Judge asks something unknown | "We haven't validated that; here is what we'd test and how." Never bluff. |
