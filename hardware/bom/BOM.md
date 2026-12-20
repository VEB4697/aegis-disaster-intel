# Bill of materials (V owns). Fill in real prices and suppliers.

Order spares of everything marked ★. Lead time is the enemy: order in week 0.

| Part | Qty/node | Purpose | Price | Supplier | Notes |
|---|---|---|---|---|---|
| ESP32 dev board / module ★ | 1 | MCU + Wi-Fi | TBD | | Use dev boards first, module on PCB v1 |
| JSN-SR04T (or equivalent) waterproof ultrasonic ★ | 1 | Flood: water level | TBD | | Blind zone ~20-25 cm |
| Rain gauge (tipping bucket) or reed + funnel | 1 | Rain intensity | TBD | | Calibrate mm/tip with a measured pour |
| Capacitive soil moisture sensor ★ | 1 | Landslide | TBD | | Calibrate per soil |
| MPU6050 (or better IMU) ★ | 1 | Tilt/movement | TBD | | Rigid mount |
| SHT31 / BME280 ★ | 1 | Heat: temp/humidity | TBD | | Radiation shield |
| SX1276 LoRa module + antenna ★ | 1 + gateway | Long-range link | TBD | | Verify band legality for India (865-867 MHz) |
| Li-ion cell (18650) + protection/charger board | 1 | Power | TBD | | Use protected cells/BMS; never charge unattended unprotected |
| Solar panel (5-6 V) | 1 | Power | TBD | | Size from measured mAh |
| IP65 enclosure / printed ASA/PETG + glands + gasket | 1 | Housing | TBD | | Fusion 360 design |
| PCB fab (5 pcs) | 1 set | Custom board | TBD | | After breadboard validation |
| Misc: connectors, caps, regulators, wire, desiccant | | | TBD | | |

Total per node: **TBD** → this number goes on a slide, so it must be real.
