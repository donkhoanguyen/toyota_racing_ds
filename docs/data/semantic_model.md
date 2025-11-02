

# 🏎️ Dataset Semantic View: Hackathon 2025 Racing Telemetry

This document outlines the structure, content, and context of the vehicle telemetry dataset provided for the Hackathon 2025, facilitating automated data processing and semantic analysis.

## 1. 📂 Data Sources & Scope

The dataset consists of vehicle telemetry logs from the TGRNA GR CUP NORTH AMERICA series.

* **Primary Data Files:** Seven $\text{ZIP}$ archives, each containing raw data logs from a specific race track.
    * `barber-motorsports-park.zip`
    * `circuit-of-the-americas.zip`
    * `indianapolis.zip`
    * `road-america.zip`
    * `sebring.zip`
    * `sonoma.zip`
    * `virginia-international-raceway.zip`
* **Contextual Data (Track Maps):** Corresponding $\text{PDF}$ maps provide spatial context for lap analysis.
    * **Sector Mapping:** Sections/sectors on the maps ($\text{S1.a, S1.b, ...}$) correlate to specific parameters in the "analysis with sections" files ($\text{IM1a, IM1, ...}$).
* **External Reference:** [Official Timing Results](http://usac.alkamelna.com/?series=06_SRO&season=25_2025) are available for race context (SRO Series, TGRNA GR CUP NORTH AMERICA 2025).

## 2. 📝 Data Dictionary: Vehicle Telemetry Parameters

The following table details the key telemetry channels available in the data logs:

| Parameter Name | Data Type (Inferred) | Unit | Description |
| :--- | :--- | :--- | :--- |
| $\text{Speed}$ | $\text{float}$ | $\text{km/h}$ | Actual vehicle speed. |
| $\text{Gear}$ | $\text{int}$ | $\text{N/A}$ | Current transmission gear selection. |
| $\text{nmot}$ | $\text{float}$ | $\text{RPM}$ | Engine revolutions per minute. |
| $\text{ath}$ | $\text{float}$ | $\%$ | Throttle blade position ($\text{0\%}$ closed, $\text{100\%}$ open). |
| $\text{aps}$ | $\text{float}$ | $\%$ | Accelerator pedal position ($\text{0\%}$ to $\text{100\%}$). |
| $\text{pbrake\_f}$ | $\text{float}$ | $\text{bar}$ | Front brake pressure. |
| $\text{pbrake\_r}$ | $\text{float}$ | $\text{bar}$ | Rear brake pressure. |
| $\text{accx\_can}$ | $\text{float}$ | $\text{G}$'s | Forward/backward acceleration (+ve = accelerating, -ve = braking). |
| $\text{accy\_can}$ | $\text{float}$ | $\text{G}$'s | Lateral acceleration (+ve = left turn, -ve = right turn). |
| $\text{Steering\_Angle}$ | $\text{float}$ | $\text{degrees}$ | Steering wheel angle ($\text{0}$ = straight, $\text{+ve}$ = clockwise, $\text{-ve}$ = counterclockwise). |
| $\text{VBOX\_Long\_Minutes}$ | $\text{float}$ | $\text{degrees}$ | GPS longitude. |
| $\text{VBOX\_Lat\_Min}$ | $\text{float}$ | $\text{degrees}$ | GPS latitude. |
| $\text{Laptrigger\_lapdist\_dls}$ | $\text{float}$ | $\text{meters}$ | Distance from start/finish line. |

## 3. ⚠️ Critical Data Notes (Anomalies & Identification)

These notes are crucial for data cleaning and accurate event/vehicle matching:

* **Timestamp Discrepancy:**
    * $\text{meta\_time}$: Time the message was received (reliable for chronological order).
    * $\text{timestamp}$: Time on the ECU (may **not** be accurate).
* **Vehicle Identification:**
    * Format: $\text{GR86-004-78}$
    * **Chassis Number:** $\text{004}$ (Unique Vehicle ID)
    * **Car Number:** $\text{78}$ (Sticker on the side, may be updated later).
    * *Recommendation:* Use the Chassis Number for unique vehicle tracking.
* **Lap Count ($\text{lap}$):**
    * The count can be lost or erroneously reported (e.g., $\text{32768}$).
    * *Recommendation:* Lap determination should primarily rely on the time values and $\text{Laptrigger\_lapdist\_dls}$ crossing zero/start line, rather than the raw $\text{lap}$ counter.