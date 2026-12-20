# LoRa gateway (H + Vaibhav)
Node --LoRa--> ESP32 + SX1276 gateway --Wi-Fi/MQTT--> backend.
- **Check the band:** India's delicensed LoRa band is 865-867 MHz. Buy 868/865-compatible modules, not 433 MHz, unless you have verified legality for your use. 
- Wi-Fi/MQTT is the primary demo link; LoRa is the "field-range" story. Make both work; never make the demo depend only on LoRa.
- Packet = same JSON fields as `backend/app/schemas.py`, compacted (use short keys + node_id) to stay small.
