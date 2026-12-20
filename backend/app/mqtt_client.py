"""MQTT ingest (A3 owns). Enabled with MQTT_ENABLED=true.
Topic: aegis/<node_id>/telemetry  payload: JSON matching schemas.Reading."""
import json, logging, os
import paho.mqtt.client as mqtt
from .schemas import Reading
from .store import STORE

log = logging.getLogger("aegis.mqtt")


def start() -> mqtt.Client | None:
    if os.getenv("MQTT_ENABLED", "false").lower() != "true":
        return None
    c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

    def on_connect(client, userdata, flags, rc, props=None):
        client.subscribe(os.getenv("MQTT_TOPIC", "aegis/+/telemetry"))
        log.info("MQTT connected rc=%s", rc)

    def on_message(client, userdata, msg):
        try:
            STORE.add(Reading(**json.loads(msg.payload)))
        except Exception as e:  # never crash the loop on a bad packet
            log.warning("bad packet on %s: %s", msg.topic, e)

    c.on_connect, c.on_message = on_connect, on_message
    c.reconnect_delay_set(min_delay=1, max_delay=30)
    c.connect_async(os.getenv("MQTT_HOST", "localhost"), int(os.getenv("MQTT_PORT", "1883")))
    c.loop_start()
    return c
