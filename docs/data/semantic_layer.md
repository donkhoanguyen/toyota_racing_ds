# Semantic Layer Documentation: Sonoma Race 1 Data

> **Generated:** 2025-11-03T00:03:02.871730
> **Track:** Sonoma Raceway
> **Race:** Race 1

This document provides comprehensive semantic descriptions for all attributes in the Sonoma Race 1 dataset. Descriptions are inferred with confidence levels to help AI systems and analysts understand the data structure.

## Table of Contents

1. [Dataset Overview](#dataset-overview)
2. [Telemetry Parameters](#telemetry-parameters)
3. [File Descriptions](#file-descriptions)
4. [Column Details](#column-details)
5. [Known Issues & Warnings](#known-issues--warnings)
6. [Data Relationships](#data-relationships)

---

## Dataset Overview

- **Series:** TGRNA GR CUP NORTH AMERICA (SRO)
- **Track:** Sonoma Raceway
- **Race:** Race 1
- **Total Files:** 9

### File Categories

**Telemetry:** 1 file(s)
  - `sonoma_telemetry_R1.csv`

**Lap Data:** 4 file(s)
  - `99_Best 10 Laps By Driver_Race 1_Anonymized.CSV`
  - `sonoma_lap_end_time_R1.csv`
  - `sonoma_lap_start_time_R1.csv`
  - `sonoma_lap_time_R1.csv`

**Results:** 2 file(s)
  - `03_Results_Anonymized.CSV`
  - `05_Results by Class_Race 1_Anonymized.CSV`

**Sector Analysis:** 1 file(s)
  - `23_AnalysisEnduranceWithSections_Race 1_Anonymized.CSV`

**Weather:** 1 file(s)
  - `26_Weather_Race 1_Anonymized.CSV`

---

## Telemetry Parameters

Known telemetry parameters available in the telemetry data files:

| Parameter | Category | Unit | Description |
|-----------|----------|------|-------------|
| `Speed` | Speed & Drivetrain | km/h | Actual vehicle speed. |
| `Gear` | Speed & Drivetrain | N/A | Current transmission gear selection. |
| `nmot` | Speed & Drivetrain | RPM | Engine revolutions per minute. |
| `ath` | Throttle & Braking | % | Throttle blade position (0% closed, 100% open). |
| `aps` | Throttle & Braking | % | Accelerator pedal position (0% to 100%). |
| `pbrake_f` | Throttle & Braking | bar | Front brake pressure. |
| `pbrake_r` | Throttle & Braking | bar | Rear brake pressure. |
| `accx_can` | Acceleration & Steering | G's | Forward/backward acceleration (+ve = accelerating, -ve = braking). |
| `accy_can` | Acceleration & Steering | G's | Lateral acceleration (+ve = left turn, -ve = right turn). |
| `Steering_Angle` | Acceleration & Steering | degrees | Steering wheel angle (0 = straight, +ve = clockwise, -ve = counterclockwise). |
| `VBOX_Long_Minutes` | Position & Lap Data | degrees | GPS longitude. |
| `VBOX_Lat_Min` | Position & Lap Data | degrees | GPS latitude. |
| `Laptrigger_lapdist_dls` | Position & Lap Data | meters | Distance from start/finish line. |

---

## File Descriptions

### `03_Results_Anonymized.CSV`

**Purpose:** Overall race results with positions and timing.

**Category:** Results

**Metadata:**
- Rows: 31
- Columns: 28
- Delimiter: ;

**Columns:** 28

### `05_Results by Class_Race 1_Anonymized.CSV`

**Purpose:** Race results grouped by racing class/category.

**Category:** Results

**Metadata:**
- Rows: 31
- Columns: 12
- Delimiter: ;

**Columns:** 12

### `23_AnalysisEnduranceWithSections_Race 1_Anonymized.CSV`

**Purpose:** Detailed lap analysis with sector/section breakdowns and intermediate timing points.

**Category:** Sector Analysis

**Metadata:**
- Rows: 669
- Columns: 39
- Delimiter: ;

**Columns:** 39

### `26_Weather_Race 1_Anonymized.CSV`

**Purpose:** Weather conditions during the race (temperature, humidity, wind, pressure, rain).

**Category:** Weather

**Metadata:**
- Rows: 45
- Columns: 9
- Delimiter: ;

**Columns:** 9

### `99_Best 10 Laps By Driver_Race 1_Anonymized.CSV`

**Purpose:** Best lap times per driver (top 10 laps with lap numbers and averages).

**Category:** Lap Data

**Metadata:**
- Rows: 31
- Columns: 25
- Delimiter: ;

**Columns:** 25

### `sonoma_lap_end_time_R1.csv`

**Purpose:** Lap end timestamp records for vehicles.

**Category:** Lap Data

**Metadata:**
- Rows: 1,046
- Columns: 10
- Delimiter: ,

**Columns:** 10

### `sonoma_lap_start_time_R1.csv`

**Purpose:** Lap start timestamp records for vehicles.

**Category:** Lap Data

**Metadata:**
- Rows: 1,046
- Columns: 10
- Delimiter: ,

**Columns:** 10

### `sonoma_lap_time_R1.csv`

**Purpose:** Lap time records for vehicles.

**Category:** Lap Data

**Metadata:**
- Rows: 1,046
- Columns: 10
- Delimiter: ,

**Columns:** 10

### `sonoma_telemetry_R1.csv`

**Purpose:** Raw vehicle telemetry data in long format (one row per parameter per timestamp).

**Category:** Telemetry

**Metadata:**
- Rows: 27,476,808
- Columns: 13
- Delimiter: ,

**Columns:** 13

---

## Column Details

### `03_Results_Anonymized.CSV`

| Column | Type | Category | Unit | Description | Confidence |
|--------|------|----------|------|-------------|------------|
| `POSITION` | int64 | Results | N/A | Final race position/ranking. | 🟢 High |
| `NUMBER` | int64 | Identification | N/A | Numeric identifier (context-dependent: may be car number, driver number, etc.). | 🔴 Low |
| `STATUS` | object | Unknown | N/A | Column named "STATUS" - description to be determined from context. | 🔴 Low |
| `LAPS` | int64 | Lap Data | N/A | Lap-related data field. | 🟡 Medium |
| `TOTAL_TIME` | object | Timing | time | Total elapsed time from race start. | 🟢 High |
| `GAP_FIRST` | object | Timing | time | Time gap to first place. | 🟢 High |
| `GAP_PREVIOUS` | object | Timing | time | Time gap to previous position. | 🟢 High |
| `FL_LAPNUM` | int64 | Lap Data | N/A | Lap number identifier. | 🟡 Medium |
| `FL_TIME` | object | Sector Analysis | time | Intermediate timing point FL_TIME (maps to Unknown sector). | 🟢 High |
| `FL_KPH` | float64 | Sector Analysis | time | Intermediate timing point FL_KPH (maps to Unknown sector). | 🟢 High |
| `CLASS` | object | Results | N/A | Racing class/category (e.g., Am for Amateur). | 🟢 High |
| `GROUP` | object | Results | N/A | Racing group classification. | 🟡 Medium |
| `DIVISION` | object | Unknown | N/A | Column named "DIVISION" - description to be determined from context. | 🔴 Low |
| `VEHICLE` | object | Identification | N/A | Vehicle-related identifier. | 🟡 Medium |
| `TIRES` | float64 | Unknown | N/A | Column named "TIRES" - description to be determined from context. | 🔴 Low |
| `ECM Participant Id` | float64 | Unknown | N/A | Column named "ECM Participant Id" - description to be determined from context. | 🔴 Low |
| `ECM Team Id` | float64 | Unknown | N/A | Column named "ECM Team Id" - description to be determined from context. | 🔴 Low |
| `ECM Category Id` | float64 | Unknown | N/A | Column named "ECM Category Id" - description to be determined from context. | 🔴 Low |
| `ECM Car Id` | float64 | Identification | N/A | Vehicle-related identifier. | 🟡 Medium |
| `ECM Brand Id` | float64 | Unknown | N/A | Column named "ECM Brand Id" - description to be determined from context. | 🔴 Low |
| `ECM Country Id` | float64 | Unknown | N/A | Column named "ECM Country Id" - description to be determined from context. | 🔴 Low |
| `*Extra 7` | float64 | Unknown | N/A | Column named "*Extra 7" - description to be determined from context. | 🔴 Low |
| `*Extra 8` | float64 | Unknown | N/A | Column named "*Extra 8" - description to be determined from context. | 🔴 Low |
| `*Extra 9` | float64 | Unknown | N/A | Column named "*Extra 9" - description to be determined from context. | 🔴 Low |
| `Sort Key` | float64 | Unknown | N/A | Column named "Sort Key" - description to be determined from context. | 🔴 Low |
| `DRIVER_*Extra 3` | float64 | Identification | N/A | Driver-related identifier. | 🔴 Low |
| `DRIVER_*Extra 4` | float64 | Identification | N/A | Driver-related identifier. | 🔴 Low |
| `DRIVER_*Extra 5` | float64 | Identification | N/A | Driver-related identifier. | 🔴 Low |

<details>
<summary>Detailed Statistics: 03_Results_Anonymized.CSV</summary>

#### `POSITION`

- **Unique Values:** 31
- **Null Values:** 0 (0.0%)
- **Range:** 1.0 to 31.0
- **Mean:** 16.00
- **Sample Values:** `1`, `2`, `3`, `4`, `5`

#### `NUMBER`

- **Unique Values:** 30
- **Null Values:** 0 (0.0%)
- **Range:** 2.0 to 113.0
- **Mean:** 44.58
- **Sample Values:** `46`, `13`, `55`, `2`, `16`

#### `STATUS`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `Classified`

#### `LAPS`

- **Unique Values:** 5
- **Null Values:** 0 (0.0%)
- **Range:** 4.0 to 23.0
- **Mean:** 21.58
- **Sample Values:** `23`, `22`, `14`, `8`, `4`

#### `TOTAL_TIME`

- **Unique Values:** 31
- **Null Values:** 0 (0.0%)
- **Sample Values:** `46:44.198`, `46:44.350`, `46:45.925`, `46:46.329`, `46:47.930`

#### `GAP_FIRST`

- **Unique Values:** 31
- **Null Values:** 0 (0.0%)
- **Sample Values:** `-`, `+0.152`, `+1.727`, `+2.131`, `+3.732`

#### `GAP_PREVIOUS`

- **Unique Values:** 31
- **Null Values:** 0 (0.0%)
- **Sample Values:** `-`, `+0.152`, `+1.575`, `+0.404`, `+1.601`

#### `FL_LAPNUM`

- **Unique Values:** 14
- **Null Values:** 0 (0.0%)
- **Range:** 4.0 to 23.0
- **Mean:** 15.42
- **Sample Values:** `19`, `17`, `18`, `12`, `16`

⚠️ **Known Issues:**
  - [HIGH] Lap count can be lost or erroneously reported (e.g., 32768); rely on time values and lap distance for accurate lap determination.

#### `FL_TIME`

- **Unique Values:** 31
- **Null Values:** 0 (0.0%)
- **Sample Values:** `1:52.073`, `1:51.724`, `1:51.985`, `1:52.039`, `1:52.119`

#### `FL_KPH`

- **Unique Values:** 22
- **Null Values:** 0 (0.0%)
- **Range:** 119.0 to 123.7
- **Mean:** 122.05
- **Sample Values:** `123.3`, `123.7`, `123.4`, `123.2`, `123.0`

#### `CLASS`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `Am`

#### `GROUP`

- **Unique Values:** 1
- **Null Values:** 25 (80.65%)
- **Sample Values:** `Legends`

#### `DIVISION`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `GR Cup`

#### `VEHICLE`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `Toyota GR86`

⚠️ **Known Issues:**
  - [MEDIUM] Identify vehicles using the unique chassis number (e.g., '004' in GR86-004-78), as the car number ('78') may change.

#### `TIRES`

- **Unique Values:** 0
- **Null Values:** 31 (100.0%)

#### `ECM Participant Id`

- **Unique Values:** 0
- **Null Values:** 31 (100.0%)

#### `ECM Team Id`

- **Unique Values:** 0
- **Null Values:** 31 (100.0%)

#### `ECM Category Id`

- **Unique Values:** 0
- **Null Values:** 31 (100.0%)

#### `ECM Car Id`

- **Unique Values:** 0
- **Null Values:** 31 (100.0%)

#### `ECM Brand Id`

- **Unique Values:** 0
- **Null Values:** 31 (100.0%)

#### `ECM Country Id`

- **Unique Values:** 0
- **Null Values:** 31 (100.0%)

#### `*Extra 7`

- **Unique Values:** 0
- **Null Values:** 31 (100.0%)

#### `*Extra 8`

- **Unique Values:** 0
- **Null Values:** 31 (100.0%)

#### `*Extra 9`

- **Unique Values:** 0
- **Null Values:** 31 (100.0%)

#### `Sort Key`

- **Unique Values:** 0
- **Null Values:** 31 (100.0%)

#### `DRIVER_*Extra 3`

- **Unique Values:** 0
- **Null Values:** 31 (100.0%)

#### `DRIVER_*Extra 4`

- **Unique Values:** 0
- **Null Values:** 31 (100.0%)

#### `DRIVER_*Extra 5`

- **Unique Values:** 0
- **Null Values:** 31 (100.0%)

</details>

### `05_Results by Class_Race 1_Anonymized.CSV`

| Column | Type | Category | Unit | Description | Confidence |
|--------|------|----------|------|-------------|------------|
| `CLASS_TYPE` | object | Results | N/A | Racing class/category (e.g., Am for Amateur). | 🟢 High |
| `POS` | int64 | Results | N/A | Final race position/ranking. | 🟢 High |
| `PIC` | int64 | Results | N/A | Position in class. | 🟢 High |
| `NUMBER` | int64 | Identification | N/A | Numeric identifier (context-dependent: may be car number, driver number, etc.). | 🔴 Low |
| `VEHICLE` | object | Identification | N/A | Vehicle-related identifier. | 🟡 Medium |
| `LAPS` | int64 | Lap Data | N/A | Lap-related data field. | 🟡 Medium |
| `ELAPSED` | object | Lap Data | N/A | Lap-related data field. | 🟡 Medium |
| `GAP_FIRST` | object | Timing | time | Time gap to first place. | 🟢 High |
| `GAP_PREVIOUS` | object | Timing | time | Time gap to previous position. | 🟢 High |
| `BEST_LAP_NUM` | int64 | Lap Data | N/A | Lap number identifier. | 🟡 Medium |
| `BEST_LAP_TIME` | object | Lap Data | time | Best lap time for the driver. | 🟢 High |
| `BEST_LAP_KPH` | float64 | Lap Data | N/A | Lap-related data field. | 🟡 Medium |

<details>
<summary>Detailed Statistics: 05_Results by Class_Race 1_Anonymized.CSV</summary>

#### `CLASS_TYPE`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `Am`

#### `POS`

- **Unique Values:** 31
- **Null Values:** 0 (0.0%)
- **Range:** 1.0 to 31.0
- **Mean:** 16.00
- **Sample Values:** `1`, `2`, `3`, `4`, `5`

#### `PIC`

- **Unique Values:** 31
- **Null Values:** 0 (0.0%)
- **Range:** 1.0 to 31.0
- **Mean:** 16.00
- **Sample Values:** `1`, `2`, `3`, `4`, `5`

#### `NUMBER`

- **Unique Values:** 30
- **Null Values:** 0 (0.0%)
- **Range:** 2.0 to 113.0
- **Mean:** 44.58
- **Sample Values:** `46`, `13`, `55`, `2`, `16`

#### `VEHICLE`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `Toyota GR86`

⚠️ **Known Issues:**
  - [MEDIUM] Identify vehicles using the unique chassis number (e.g., '004' in GR86-004-78), as the car number ('78') may change.

#### `LAPS`

- **Unique Values:** 5
- **Null Values:** 0 (0.0%)
- **Range:** 4.0 to 23.0
- **Mean:** 21.58
- **Sample Values:** `23`, `22`, `14`, `8`, `4`

#### `ELAPSED`

- **Unique Values:** 31
- **Null Values:** 0 (0.0%)
- **Sample Values:** `46:44.198`, `46:44.350`, `46:45.925`, `46:46.329`, `46:47.930`

#### `GAP_FIRST`

- **Unique Values:** 30
- **Null Values:** 1 (3.23%)
- **Sample Values:** `+0.152`, `+1.727`, `+2.131`, `+3.732`, `+4.881`

#### `GAP_PREVIOUS`

- **Unique Values:** 30
- **Null Values:** 1 (3.23%)
- **Sample Values:** `+0.152`, `+1.575`, `+0.404`, `+1.601`, `+1.149`

#### `BEST_LAP_NUM`

- **Unique Values:** 14
- **Null Values:** 0 (0.0%)
- **Range:** 4.0 to 23.0
- **Mean:** 15.42
- **Sample Values:** `19`, `17`, `18`, `12`, `16`

#### `BEST_LAP_TIME`

- **Unique Values:** 31
- **Null Values:** 0 (0.0%)
- **Sample Values:** `1:52.073`, `1:51.724`, `1:51.985`, `1:52.039`, `1:52.119`

#### `BEST_LAP_KPH`

- **Unique Values:** 22
- **Null Values:** 0 (0.0%)
- **Range:** 119.0 to 123.7
- **Mean:** 122.05
- **Sample Values:** `123.3`, `123.7`, `123.4`, `123.2`, `123.0`

</details>

### `23_AnalysisEnduranceWithSections_Race 1_Anonymized.CSV`

| Column | Type | Category | Unit | Description | Confidence |
|--------|------|----------|------|-------------|------------|
| `NUMBER` | int64 | Identification | N/A | Numeric identifier (context-dependent: may be car number, driver number, etc.). | 🔴 Low |
| ` DRIVER_NUMBER` | int64 | Identification | N/A | Driver number identifier. | 🟡 Medium |
| ` LAP_NUMBER` | int64 | Lap Data | N/A | Lap number identifier. | 🟡 Medium |
| ` LAP_TIME` | object | Lap Data | N/A | Lap end timestamp. | 🟢 High |
| ` LAP_IMPROVEMENT` | int64 | Lap Data | N/A | Lap time improvement indicator. | 🟡 Medium |
| ` CROSSING_FINISH_LINE_IN_PIT` | object | Pit Strategy | boolean | Flag indicating if vehicle crossed finish line while in pit. | 🟢 High |
| ` S1` | object | Sector Analysis | time | Sector 1 time. | 🟢 High |
| ` S1_IMPROVEMENT` | int64 | Sector Analysis | N/A | Sector 1 time improvement indicator. | 🟢 High |
| ` S2` | object | Sector Analysis | time | Sector 2 time. | 🟢 High |
| ` S2_IMPROVEMENT` | int64 | Sector Analysis | N/A | Sector 2 time improvement indicator. | 🟢 High |
| ` S3` | object | Sector Analysis | time | Sector 3 time. | 🟢 High |
| ` S3_IMPROVEMENT` | int64 | Sector Analysis | N/A | Sector 3 time improvement indicator. | 🟢 High |
| ` KPH` | float64 | Telemetry | km/h | Speed in kilometers per hour. | 🟢 High |
| ` ELAPSED` | object | Lap Data | N/A | Lap-related data field. | 🟡 Medium |
| ` HOUR` | object | Timing | N/A | Time in HH:MM:SS format. | 🟢 High |
| `S1_LARGE` | object | Sector Analysis | time | Sector 1 time in large format. | 🟡 Medium |
| `S2_LARGE` | object | Sector Analysis | time | Sector 2 time in large format. | 🟡 Medium |
| `S3_LARGE` | object | Sector Analysis | time | Sector 3 time in large format. | 🟡 Medium |
| `TOP_SPEED` | float64 | Telemetry | km/h | Top speed achieved. | 🟢 High |
| `PIT_TIME` | object | Timing | N/A | Time measurement or timestamp. | 🟡 Medium |
| `CLASS` | object | Results | N/A | Racing class/category (e.g., Am for Amateur). | 🟢 High |
| `GROUP` | float64 | Results | N/A | Racing group classification. | 🟡 Medium |
| `MANUFACTURER` | object | Identification | N/A | Vehicle or manufacturer name. | 🟡 Medium |
| `FLAG_AT_FL` | object | Sector Analysis | time | Intermediate timing point FLAG_AT_FL (maps to Unknown sector). | 🟢 High |
| `S1_SECONDS` | float64 | Sector Analysis | seconds | Sector 1 time in seconds. | 🟢 High |
| `S2_SECONDS` | float64 | Sector Analysis | seconds | Sector 2 time in seconds. | 🟢 High |
| `S3_SECONDS` | float64 | Sector Analysis | seconds | Sector 3 time in seconds. | 🟢 High |
| `IM1a_time` | object | Sector Analysis | time | Intermediate timing point IM1a_time (maps to Unknown sector). | 🟢 High |
| `IM1a_elapsed` | object | Lap Data | N/A | Lap-related data field. | 🟡 Medium |
| `INT-1_time` | float64 | Sector Analysis | time | Intermediate timing point between sectors (INT-1_time). | 🟡 Medium |
| `INT-1_elapsed` | object | Lap Data | N/A | Lap-related data field. | 🟡 Medium |
| `IM2a_time` | float64 | Sector Analysis | time | Intermediate timing point IM2a_time (maps to Unknown sector). | 🟢 High |
| `IM2a_elapsed` | object | Lap Data | N/A | Lap-related data field. | 🟡 Medium |
| `INT-2_time` | float64 | Sector Analysis | time | Intermediate timing point between sectors (INT-2_time). | 🟡 Medium |
| `INT-2_elapsed` | object | Lap Data | N/A | Lap-related data field. | 🟡 Medium |
| `IM3a_time` | float64 | Sector Analysis | time | Intermediate timing point IM3a_time (maps to Unknown sector). | 🟢 High |
| `IM3a_elapsed` | object | Lap Data | N/A | Lap-related data field. | 🟡 Medium |
| `FL_time` | float64 | Sector Analysis | time | Intermediate timing point FL_time (maps to Unknown sector). | 🟢 High |
| `FL_elapsed` | object | Lap Data | N/A | Lap-related data field. | 🟡 Medium |

<details>
<summary>Detailed Statistics: 23_AnalysisEnduranceWithSections_Race 1_Anonymized.CSV</summary>

#### `NUMBER`

- **Unique Values:** 30
- **Null Values:** 0 (0.0%)
- **Range:** 2.0 to 113.0
- **Mean:** 44.75
- **Sample Values:** `3`, `11`, `113`, `12`, `13`

#### ` DRIVER_NUMBER`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Range:** 1.0 to 1.0
- **Mean:** 1.00
- **Sample Values:** `1`

#### ` LAP_NUMBER`

- **Unique Values:** 23
- **Null Values:** 0 (0.0%)
- **Range:** 1.0 to 23.0
- **Mean:** 11.74
- **Sample Values:** `1`, `2`, `3`, `4`, `5`

#### ` LAP_TIME`

- **Unique Values:** 647
- **Null Values:** 0 (0.0%)
- **Sample Values:** `2:44.364`, `2:01.931`, `1:56.717`, `1:56.554`, `2:03.062`

#### ` LAP_IMPROVEMENT`

- **Unique Values:** 3
- **Null Values:** 0 (0.0%)
- **Range:** 0.0 to 3.0
- **Mean:** 0.09
- **Sample Values:** `0`, `2`, `3`

#### ` CROSSING_FINISH_LINE_IN_PIT`

- **Unique Values:** 1
- **Null Values:** 664 (99.25%)
- **Sample Values:** `B`

#### ` S1`

- **Unique Values:** 597
- **Null Values:** 0 (0.0%)
- **Sample Values:** `1:02.814`, `42.808`, `39.854`, `39.428`, `39.748`

#### ` S1_IMPROVEMENT`

- **Unique Values:** 3
- **Null Values:** 0 (0.0%)
- **Range:** 0.0 to 3.0
- **Mean:** 0.09
- **Sample Values:** `0`, `2`, `3`

#### ` S2`

- **Unique Values:** 597
- **Null Values:** 1 (0.15%)
- **Sample Values:** `50.444`, `39.608`, `38.183`, `37.968`, `41.984`

#### ` S2_IMPROVEMENT`

- **Unique Values:** 3
- **Null Values:** 0 (0.0%)
- **Range:** 0.0 to 3.0
- **Mean:** 0.09
- **Sample Values:** `0`, `2`, `3`

#### ` S3`

- **Unique Values:** 590
- **Null Values:** 1 (0.15%)
- **Sample Values:** `51.106`, `39.515`, `38.680`, `39.158`, `41.330`

#### ` S3_IMPROVEMENT`

- **Unique Values:** 3
- **Null Values:** 0 (0.0%)
- **Range:** 0.0 to 3.0
- **Mean:** 0.09
- **Sample Values:** `0`, `2`, `3`

#### ` KPH`

- **Unique Values:** 176
- **Null Values:** 0 (0.0%)
- **Range:** 11.2 to 123.7
- **Mean:** 113.57
- **Sample Values:** `84.1`, `113.3`, `118.4`, `118.6`, `112.3`

#### ` ELAPSED`

- **Unique Values:** 669
- **Null Values:** 0 (0.0%)
- **Sample Values:** `2:44.364`, `4:46.295`, `6:43.012`, `8:39.566`, `10:42.628`

#### ` HOUR`

- **Unique Values:** 669
- **Null Values:** 0 (0.0%)
- **Sample Values:** `14:08:33.187`, `14:10:35.118`, `14:12:31.835`, `14:14:28.389`, `14:16:31.451`

#### `S1_LARGE`

- **Unique Values:** 597
- **Null Values:** 0 (0.0%)
- **Sample Values:** `1:02.814`, `0:42.808`, `0:39.854`, `0:39.428`, `0:39.748`

#### `S2_LARGE`

- **Unique Values:** 597
- **Null Values:** 1 (0.15%)
- **Sample Values:** `0:50.444`, `0:39.608`, `0:38.183`, `0:37.968`, `0:41.984`

#### `S3_LARGE`

- **Unique Values:** 590
- **Null Values:** 1 (0.15%)
- **Sample Values:** `0:51.106`, `0:39.515`, `0:38.680`, `0:39.158`, `0:41.330`

#### `TOP_SPEED`

- **Unique Values:** 63
- **Null Values:** 13 (1.94%)
- **Range:** 114.0 to 190.1
- **Mean:** 177.48
- **Sample Values:** `150.0`, `177.0`, `184.3`, `159.1`, `135.0`

#### `PIT_TIME`

- **Unique Values:** 5
- **Null Values:** 664 (99.25%)
- **Sample Values:** `0:02:24.558`, `0:00:46.801`, `0:18:46.455`, `0:00:46.614`, `0:00:46.265`

#### `CLASS`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `Am`

#### `GROUP`

- **Unique Values:** 0
- **Null Values:** 669 (100.0%)

#### `MANUFACTURER`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `Toyota Gazoo Racing`

#### `FLAG_AT_FL`

- **Unique Values:** 3
- **Null Values:** 0 (0.0%)
- **Sample Values:** `GF`, `FCY`, `FF`

#### `S1_SECONDS`

- **Unique Values:** 597
- **Null Values:** 0 (0.0%)
- **Range:** 37.354 to 1129.661
- **Mean:** 43.61
- **Sample Values:** `62.814`, `42.808`, `39.854`, `39.428`, `39.748`

#### `S2_SECONDS`

- **Unique Values:** 597
- **Null Values:** 1 (0.15%)
- **Range:** 36.83 to 62.306
- **Mean:** 40.81
- **Sample Values:** `50.444`, `39.608`, `38.183`, `37.968`, `41.984`

#### `S3_SECONDS`

- **Unique Values:** 590
- **Null Values:** 1 (0.15%)
- **Range:** 37.26 to 104.463
- **Mean:** 41.21
- **Sample Values:** `51.106`, `39.515`, `38.68`, `39.158`, `41.33`

#### `IM1a_time`

- **Unique Values:** 526
- **Null Values:** 42 (6.28%)
- **Sample Values:** `18.071`, `16.326`, `16.581`, `16.868`, `24.653`

#### `IM1a_elapsed`

- **Unique Values:** 526
- **Null Values:** 42 (6.28%)
- **Sample Values:** `18.071`, `16.326`, `16.581`, `16.868`, `24.653`

#### `INT-1_time`

- **Unique Values:** 530
- **Null Values:** 42 (6.28%)
- **Range:** 21.939 to 45.375
- **Mean:** 24.12
- **Sample Values:** `24.737`, `23.528`, `22.847`, `22.88`, `40.323`

#### `INT-1_elapsed`

- **Unique Values:** 597
- **Null Values:** 0 (0.0%)
- **Sample Values:** `1:02.814`, `42.808`, `39.854`, `39.428`, `39.748`

#### `IM2a_time`

- **Unique Values:** 523
- **Null Values:** 7 (1.05%)
- **Range:** 15.225 to 32.047
- **Mean:** 17.46
- **Sample Values:** `23.431`, `16.088`, `16.03`, `15.866`, `17.5`

#### `IM2a_elapsed`

- **Unique Values:** 615
- **Null Values:** 7 (1.05%)
- **Sample Values:** `1:26.245`, `58.896`, `55.884`, `55.294`, `57.248`

#### `INT-2_time`

- **Unique Values:** 545
- **Null Values:** 8 (1.2%)
- **Range:** 21.241 to 34.154
- **Mean:** 23.37
- **Sample Values:** `27.013`, `23.52`, `22.153`, `22.102`, `24.484`

#### `INT-2_elapsed`

- **Unique Values:** 634
- **Null Values:** 1 (0.15%)
- **Sample Values:** `1:53.258`, `1:22.416`, `1:18.037`, `1:17.396`, `1:21.732`

#### `IM3a_time`

- **Unique Values:** 536
- **Null Values:** 14 (2.09%)
- **Range:** 14.007 to 50.982
- **Mean:** 15.62
- **Sample Values:** `21.138`, `15.312`, `14.867`, `14.936`, `15.383`

#### `IM3a_elapsed`

- **Unique Values:** 631
- **Null Values:** 13 (1.94%)
- **Sample Values:** `2:14.396`, `1:37.728`, `1:32.904`, `1:32.332`, `1:37.115`

#### `FL_time`

- **Unique Values:** 526
- **Null Values:** 13 (1.94%)
- **Range:** 22.786 to 53.639
- **Mean:** 25.62
- **Sample Values:** `29.968`, `24.203`, `23.813`, `24.222`, `25.947`

#### `FL_elapsed`

- **Unique Values:** 647
- **Null Values:** 0 (0.0%)
- **Sample Values:** `2:44.364`, `2:01.931`, `1:56.717`, `1:56.554`, `2:03.062`

</details>

### `26_Weather_Race 1_Anonymized.CSV`

| Column | Type | Category | Unit | Description | Confidence |
|--------|------|----------|------|-------------|------------|
| `TIME_UTC_SECONDS` | int64 | Timing | N/A | Time measurement or timestamp. | 🟡 Medium |
| `TIME_UTC_STR` | object | Timing | N/A | Time measurement or timestamp. | 🟡 Medium |
| `AIR_TEMP` | float64 | Weather | Celsius | Air temperature reading. | 🟢 High |
| `TRACK_TEMP` | float64 | Weather | Celsius | Track surface temperature. | 🟢 High |
| `HUMIDITY` | float64 | Weather | % | Relative humidity percentage. | 🟢 High |
| `PRESSURE` | float64 | Weather | hPa | Atmospheric pressure. | 🟢 High |
| `WIND_SPEED` | float64 | Weather | m/s or km/h | Wind speed. | 🟢 High |
| `WIND_DIRECTION` | int64 | Weather | degrees | Wind direction in degrees. | 🟢 High |
| `RAIN` | int64 | Weather | boolean | Rain indicator (0=no rain, 1=rain). | 🟢 High |

<details>
<summary>Detailed Statistics: 26_Weather_Race 1_Anonymized.CSV</summary>

#### `TIME_UTC_SECONDS`

- **Unique Values:** 45
- **Null Values:** 0 (0.0%)
- **Range:** 1743282362.0 to 1743285120.0
- **Mean:** 1743283740.87
- **Sample Values:** `1743282362`, `1743282424`, `1743282487`, `1743282550`, `1743282612`

#### `TIME_UTC_STR`

- **Unique Values:** 45
- **Null Values:** 0 (0.0%)
- **Sample Values:** `3/29/2025 9:06:02 PM`, `3/29/2025 9:07:04 PM`, `3/29/2025 9:08:07 PM`, `3/29/2025 9:09:10 PM`, `3/29/2025 9:10:12 PM`

#### `AIR_TEMP`

- **Unique Values:** 31
- **Null Values:** 0 (0.0%)
- **Range:** 15.61 to 16.49
- **Mean:** 16.00
- **Sample Values:** `15.8`, `15.91`, `15.94`, `15.89`, `15.98`

#### `TRACK_TEMP`

- **Unique Values:** 19
- **Null Values:** 0 (0.0%)
- **Range:** 30.2 to 32.2
- **Mean:** 31.15
- **Sample Values:** `32.2`, `32.1`, `32.0`, `31.8`, `31.7`

#### `HUMIDITY`

- **Unique Values:** 42
- **Null Values:** 0 (0.0%)
- **Range:** 46.06 to 48.75
- **Mean:** 47.57
- **Sample Values:** `48.34`, `48.75`, `47.72`, `47.76`, `47.15`

#### `PRESSURE`

- **Unique Values:** 5
- **Null Values:** 0 (0.0%)
- **Range:** 1011.6 to 1012.0
- **Mean:** 1011.79
- **Sample Values:** `1011.9`, `1012.0`, `1011.8`, `1011.7`, `1011.6`

#### `WIND_SPEED`

- **Unique Values:** 18
- **Null Values:** 0 (0.0%)
- **Range:** 1.44 to 11.52
- **Mean:** 5.10
- **Sample Values:** `5.04`, `2.88`, `6.48`, `4.68`, `5.4`

#### `WIND_DIRECTION`

- **Unique Values:** 43
- **Null Values:** 0 (0.0%)
- **Range:** 1.0 to 341.0
- **Mean:** 171.58
- **Sample Values:** `199`, `1`, `176`, `78`, `105`

#### `RAIN`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Range:** 0.0 to 0.0
- **Mean:** 0.00
- **Sample Values:** `0`

</details>

### `99_Best 10 Laps By Driver_Race 1_Anonymized.CSV`

| Column | Type | Category | Unit | Description | Confidence |
|--------|------|----------|------|-------------|------------|
| `NUMBER` | int64 | Identification | N/A | Numeric identifier (context-dependent: may be car number, driver number, etc.). | 🔴 Low |
| `VEHICLE` | object | Identification | N/A | Vehicle-related identifier. | 🟡 Medium |
| `CLASS` | object | Results | N/A | Racing class/category (e.g., Am for Amateur). | 🟢 High |
| `TOTAL_DRIVER_LAPS` | int64 | Lap Data | N/A | Lap-related data field. | 🟡 Medium |
| `BESTLAP_1` | object | Lap Data | N/A | Lap-related data field. | 🟡 Medium |
| `BESTLAP_1_LAPNUM` | int64 | Lap Data | N/A | Lap number identifier. | 🟡 Medium |
| `BESTLAP_2` | object | Lap Data | N/A | Lap-related data field. | 🟡 Medium |
| `BESTLAP_2_LAPNUM` | int64 | Lap Data | N/A | Lap number identifier. | 🟡 Medium |
| `BESTLAP_3` | object | Lap Data | N/A | Lap-related data field. | 🟡 Medium |
| `BESTLAP_3_LAPNUM` | int64 | Lap Data | N/A | Lap number identifier. | 🟡 Medium |
| `BESTLAP_4` | object | Lap Data | N/A | Lap-related data field. | 🟡 Medium |
| `BESTLAP_4_LAPNUM` | int64 | Lap Data | N/A | Lap number identifier. | 🟡 Medium |
| `BESTLAP_5` | object | Lap Data | N/A | Lap-related data field. | 🟡 Medium |
| `BESTLAP_5_LAPNUM` | int64 | Lap Data | N/A | Lap number identifier. | 🟡 Medium |
| `BESTLAP_6` | object | Lap Data | N/A | Lap-related data field. | 🟡 Medium |
| `BESTLAP_6_LAPNUM` | int64 | Lap Data | N/A | Lap number identifier. | 🟡 Medium |
| `BESTLAP_7` | object | Lap Data | N/A | Lap-related data field. | 🟡 Medium |
| `BESTLAP_7_LAPNUM` | int64 | Lap Data | N/A | Lap number identifier. | 🟡 Medium |
| `BESTLAP_8` | object | Lap Data | N/A | Lap-related data field. | 🟡 Medium |
| `BESTLAP_8_LAPNUM` | int64 | Lap Data | N/A | Lap number identifier. | 🟡 Medium |
| `BESTLAP_9` | object | Lap Data | N/A | Lap-related data field. | 🟡 Medium |
| `BESTLAP_9_LAPNUM` | int64 | Lap Data | N/A | Lap number identifier. | 🟡 Medium |
| `BESTLAP_10` | object | Lap Data | N/A | Lap-related data field. | 🟡 Medium |
| `BESTLAP_10_LAPNUM` | int64 | Lap Data | N/A | Lap number identifier. | 🟡 Medium |
| `AVERAGE` | object | Statistics | N/A | Average value calculation. | 🟡 Medium |

<details>
<summary>Detailed Statistics: 99_Best 10 Laps By Driver_Race 1_Anonymized.CSV</summary>

#### `NUMBER`

- **Unique Values:** 30
- **Null Values:** 0 (0.0%)
- **Range:** 2.0 to 113.0
- **Mean:** 44.58
- **Sample Values:** `80`, `113`, `17`, `93`, `50`

#### `VEHICLE`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `Toyota GR86`

⚠️ **Known Issues:**
  - [MEDIUM] Identify vehicles using the unique chassis number (e.g., '004' in GR86-004-78), as the car number ('78') may change.

#### `CLASS`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `Am`

#### `TOTAL_DRIVER_LAPS`

- **Unique Values:** 5
- **Null Values:** 0 (0.0%)
- **Range:** 4.0 to 23.0
- **Mean:** 21.58
- **Sample Values:** `23`, `22`, `8`, `4`, `14`

#### `BESTLAP_1`

- **Unique Values:** 31
- **Null Values:** 0 (0.0%)
- **Sample Values:** `1:55.840`, `1:53.303`, `1:53.277`, `1:53.915`, `1:52.948`

#### `BESTLAP_1_LAPNUM`

- **Unique Values:** 14
- **Null Values:** 0 (0.0%)
- **Range:** 4.0 to 23.0
- **Mean:** 15.42
- **Sample Values:** `13`, `4`, `20`, `22`, `12`

⚠️ **Known Issues:**
  - [HIGH] Lap count can be lost or erroneously reported (e.g., 32768); rely on time values and lap distance for accurate lap determination.

#### `BESTLAP_2`

- **Unique Values:** 31
- **Null Values:** 0 (0.0%)
- **Sample Values:** `1:56.108`, `1:53.345`, `1:53.659`, `1:53.925`, `1:52.974`

#### `BESTLAP_2_LAPNUM`

- **Unique Values:** 14
- **Null Values:** 0 (0.0%)
- **Range:** 3.0 to 22.0
- **Mean:** 14.74
- **Sample Values:** `9`, `17`, `10`, `19`, `16`

⚠️ **Known Issues:**
  - [HIGH] Lap count can be lost or erroneously reported (e.g., 32768); rely on time values and lap distance for accurate lap determination.

#### `BESTLAP_3`

- **Unique Values:** 30
- **Null Values:** 0 (0.0%)
- **Sample Values:** `1:56.159`, `1:53.393`, `1:53.938`, `1:53.978`, `1:52.989`

#### `BESTLAP_3_LAPNUM`

- **Unique Values:** 14
- **Null Values:** 0 (0.0%)
- **Range:** 2.0 to 22.0
- **Mean:** 15.23
- **Sample Values:** `14`, `19`, `9`, `15`, `17`

⚠️ **Known Issues:**
  - [HIGH] Lap count can be lost or erroneously reported (e.g., 32768); rely on time values and lap distance for accurate lap determination.

#### `BESTLAP_4`

- **Unique Values:** 30
- **Null Values:** 1 (3.23%)
- **Sample Values:** `1:56.204`, `1:53.427`, `1:54.137`, `1:54.156`, `1:53.246`

#### `BESTLAP_4_LAPNUM`

- **Unique Values:** 17
- **Null Values:** 0 (0.0%)
- **Range:** 0.0 to 23.0
- **Mean:** 14.61
- **Sample Values:** `12`, `4`, `14`, `21`, `17`

⚠️ **Known Issues:**
  - [HIGH] Lap count can be lost or erroneously reported (e.g., 32768); rely on time values and lap distance for accurate lap determination.

#### `BESTLAP_5`

- **Unique Values:** 30
- **Null Values:** 1 (3.23%)
- **Sample Values:** `1:56.485`, `1:53.490`, `1:54.148`, `1:54.196`, `1:53.279`

#### `BESTLAP_5_LAPNUM`

- **Unique Values:** 18
- **Null Values:** 0 (0.0%)
- **Range:** 0.0 to 23.0
- **Mean:** 13.87
- **Sample Values:** `3`, `9`, `11`, `15`, `13`

⚠️ **Known Issues:**
  - [HIGH] Lap count can be lost or erroneously reported (e.g., 32768); rely on time values and lap distance for accurate lap determination.

#### `BESTLAP_6`

- **Unique Values:** 30
- **Null Values:** 1 (3.23%)
- **Sample Values:** `1:56.555`, `1:53.605`, `1:54.420`, `1:54.272`, `1:53.422`

#### `BESTLAP_6_LAPNUM`

- **Unique Values:** 15
- **Null Values:** 0 (0.0%)
- **Range:** 0.0 to 23.0
- **Mean:** 14.97
- **Sample Values:** `4`, `16`, `14`, `23`, `10`

⚠️ **Known Issues:**
  - [HIGH] Lap count can be lost or erroneously reported (e.g., 32768); rely on time values and lap distance for accurate lap determination.

#### `BESTLAP_7`

- **Unique Values:** 30
- **Null Values:** 1 (3.23%)
- **Sample Values:** `1:56.733`, `1:53.641`, `1:54.477`, `1:54.306`, `1:53.608`

#### `BESTLAP_7_LAPNUM`

- **Unique Values:** 18
- **Null Values:** 0 (0.0%)
- **Range:** 0.0 to 23.0
- **Mean:** 14.90
- **Sample Values:** `23`, `14`, `22`, `9`, `16`

⚠️ **Known Issues:**
  - [HIGH] Lap count can be lost or erroneously reported (e.g., 32768); rely on time values and lap distance for accurate lap determination.

#### `BESTLAP_8`

- **Unique Values:** 29
- **Null Values:** 2 (6.45%)
- **Sample Values:** `1:56.786`, `1:53.877`, `1:54.624`, `1:54.313`, `1:53.632`

#### `BESTLAP_8_LAPNUM`

- **Unique Values:** 17
- **Null Values:** 0 (0.0%)
- **Range:** 0.0 to 22.0
- **Mean:** 12.74
- **Sample Values:** `16`, `12`, `13`, `10`, `21`

⚠️ **Known Issues:**
  - [HIGH] Lap count can be lost or erroneously reported (e.g., 32768); rely on time values and lap distance for accurate lap determination.

#### `BESTLAP_9`

- **Unique Values:** 29
- **Null Values:** 2 (6.45%)
- **Sample Values:** `1:56.857`, `1:53.905`, `1:54.742`, `1:54.466`, `1:53.650`

#### `BESTLAP_9_LAPNUM`

- **Unique Values:** 15
- **Null Values:** 0 (0.0%)
- **Range:** 0.0 to 23.0
- **Mean:** 14.39
- **Sample Values:** `11`, `21`, `15`, `17`, `13`

⚠️ **Known Issues:**
  - [HIGH] Lap count can be lost or erroneously reported (e.g., 32768); rely on time values and lap distance for accurate lap determination.

#### `BESTLAP_10`

- **Unique Values:** 29
- **Null Values:** 2 (6.45%)
- **Sample Values:** `1:56.888`, `1:53.963`, `1:54.748`, `1:54.741`, `1:53.730`

#### `BESTLAP_10_LAPNUM`

- **Unique Values:** 16
- **Null Values:** 0 (0.0%)
- **Range:** 0.0 to 23.0
- **Mean:** 13.52
- **Sample Values:** `17`, `10`, `23`, `22`, `14`

⚠️ **Known Issues:**
  - [HIGH] Lap count can be lost or erroneously reported (e.g., 32768); rely on time values and lap distance for accurate lap determination.

#### `AVERAGE`

- **Unique Values:** 31
- **Null Values:** 0 (0.0%)
- **Sample Values:** `1:56.461`, `1:53.594`, `1:54.217`, `1:54.226`, `1:53.347`

</details>

### `sonoma_lap_end_time_R1.csv`

| Column | Type | Category | Unit | Description | Confidence |
|--------|------|----------|------|-------------|------------|
| `meta_source` | object | Metadata | N/A | Data source identifier (e.g., Kafka topic). | 🟢 High |
| `meta_time` | object | Metadata | N/A | Time the message was received (reliable for chronological order). | 🟢 High |
| `meta_event` | object | Metadata | N/A | Event identifier (race/event code). | 🟢 High |
| `meta_session` | object | Metadata | N/A | Session identifier (e.g., R1 for Race 1). | 🟢 High |
| `timestamp` | object | Timing | N/A | Time on the ECU (may not be accurate; use meta_time for reliable ordering). | 🟢 High |
| `vehicle_id` | object | Identification | N/A | Vehicle identifier in format GR86-XXX-YYY (XXX=chassis number, YYY=car number). Use chassis number for unique identification. | 🟢 High |
| `outing` | int64 | Metadata | N/A | Outing/session number identifier. | 🟡 Medium |
| `lap` | int64 | Lap Data | N/A | Lap number (may be lost or erroneously reported, e.g., 32768). Use time values and lap distance for accurate lap determination. | 🟢 High |
| `expire_at` | float64 | Metadata | N/A | Expiration timestamp (may be unused). | 🔴 Low |
| `value` | object | Timing | N/A | Timestamp value for the event. | 🟡 Medium |

<details>
<summary>Detailed Statistics: sonoma_lap_end_time_R1.csv</summary>

#### `meta_source`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `kafka:gr-raw`

#### `meta_time`

- **Unique Values:** 1,018
- **Null Values:** 0 (0.0%)
- **Sample Values:** `2025-03-30T20:41:20.639Z`, `2025-03-30T19:45:10.621Z`, `2025-03-30T16:28:57.301Z`, `2025-03-30T15:02:54.795Z`, `2025-03-30T15:02:35.038Z`

#### `meta_event`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `I_R01_2025-03-30`

#### `meta_session`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `R1`

#### `timestamp`

- **Unique Values:** 1,046
- **Null Values:** 0 (0.0%)
- **Sample Values:** `2025-03-30T20:41:20.492Z`, `2025-03-30T19:45:08.998Z`, `2025-03-30T16:28:51.258Z`, `2025-03-30T15:02:54.012Z`, `2025-03-30T15:02:34.561Z`

⚠️ **Known Issues:**
  - [HIGH] ECU time may not be accurate; use meta_time for reliable message ordering.

#### `vehicle_id`

- **Unique Values:** 31
- **Null Values:** 0 (0.0%)
- **Sample Values:** `GR86-002-002`, `GR86-003-017`, `GR86-004-078`, `GR86-006-007`, `GR86-008-113`

⚠️ **Known Issues:**
  - [MEDIUM] Identify vehicles using the unique chassis number (e.g., '004' in GR86-004-78), as the car number ('78') may change.

#### `outing`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Range:** 0.0 to 0.0
- **Mean:** 0.00
- **Sample Values:** `0`

#### `lap`

- **Unique Values:** 28
- **Null Values:** 0 (0.0%)
- **Range:** 0.0 to 32768.0
- **Mean:** 3770.08
- **Sample Values:** `23`, `32768`, `7`, `0`, `26`

⚠️ **Known Issues:**
  - [HIGH] Lap count can be lost or erroneously reported (e.g., 32768); rely on time values and lap distance for accurate lap determination.

#### `expire_at`

- **Unique Values:** 0
- **Null Values:** 1,046 (100.0%)

#### `value`

- **Unique Values:** 1,046
- **Null Values:** 0 (0.0%)
- **Sample Values:** `2025-03-30T20:41:20.492Z`, `2025-03-30T19:45:08.998Z`, `2025-03-30T16:28:51.258Z`, `2025-03-30T15:02:54.012Z`, `2025-03-30T15:02:34.561Z`

</details>

### `sonoma_lap_start_time_R1.csv`

| Column | Type | Category | Unit | Description | Confidence |
|--------|------|----------|------|-------------|------------|
| `meta_source` | object | Metadata | N/A | Data source identifier (e.g., Kafka topic). | 🟢 High |
| `meta_time` | object | Metadata | N/A | Time the message was received (reliable for chronological order). | 🟢 High |
| `meta_event` | object | Metadata | N/A | Event identifier (race/event code). | 🟢 High |
| `meta_session` | object | Metadata | N/A | Session identifier (e.g., R1 for Race 1). | 🟢 High |
| `timestamp` | object | Timing | N/A | Time on the ECU (may not be accurate; use meta_time for reliable ordering). | 🟢 High |
| `vehicle_id` | object | Identification | N/A | Vehicle identifier in format GR86-XXX-YYY (XXX=chassis number, YYY=car number). Use chassis number for unique identification. | 🟢 High |
| `outing` | int64 | Metadata | N/A | Outing/session number identifier. | 🟡 Medium |
| `lap` | int64 | Lap Data | N/A | Lap number (may be lost or erroneously reported, e.g., 32768). Use time values and lap distance for accurate lap determination. | 🟢 High |
| `expire_at` | float64 | Metadata | N/A | Expiration timestamp (may be unused). | 🔴 Low |
| `value` | object | Timing | N/A | Timestamp value for the event. | 🟡 Medium |

<details>
<summary>Detailed Statistics: sonoma_lap_start_time_R1.csv</summary>

#### `meta_source`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `kafka:gr-raw`

#### `meta_time`

- **Unique Values:** 1,019
- **Null Values:** 0 (0.0%)
- **Sample Values:** `2025-03-30T20:41:22.496Z`, `2025-03-30T19:45:10.621Z`, `2025-03-30T16:28:57.301Z`, `2025-03-30T15:02:54.795Z`, `2025-03-30T15:02:35.039Z`

#### `meta_event`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `I_R01_2025-03-30`

#### `meta_session`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `R1`

#### `timestamp`

- **Unique Values:** 1,045
- **Null Values:** 0 (0.0%)
- **Sample Values:** `2025-03-30T20:41:20.493Z`, `2025-03-30T19:45:08.999Z`, `2025-03-30T16:28:51.259Z`, `2025-03-30T15:02:54.013Z`, `2025-03-30T15:02:34.562Z`

⚠️ **Known Issues:**
  - [HIGH] ECU time may not be accurate; use meta_time for reliable message ordering.

#### `vehicle_id`

- **Unique Values:** 31
- **Null Values:** 0 (0.0%)
- **Sample Values:** `GR86-002-002`, `GR86-003-017`, `GR86-004-078`, `GR86-006-007`, `GR86-008-113`

⚠️ **Known Issues:**
  - [MEDIUM] Identify vehicles using the unique chassis number (e.g., '004' in GR86-004-78), as the car number ('78') may change.

#### `outing`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Range:** 0.0 to 0.0
- **Mean:** 0.00
- **Sample Values:** `0`

#### `lap`

- **Unique Values:** 28
- **Null Values:** 0 (0.0%)
- **Range:** 0.0 to 32768.0
- **Mean:** 3550.53
- **Sample Values:** `24`, `1`, `32768`, `0`, `26`

⚠️ **Known Issues:**
  - [HIGH] Lap count can be lost or erroneously reported (e.g., 32768); rely on time values and lap distance for accurate lap determination.

#### `expire_at`

- **Unique Values:** 0
- **Null Values:** 1,046 (100.0%)

#### `value`

- **Unique Values:** 1,045
- **Null Values:** 0 (0.0%)
- **Sample Values:** `2025-03-30T20:41:20.493Z`, `2025-03-30T19:45:08.999Z`, `2025-03-30T16:28:51.259Z`, `2025-03-30T15:02:54.013Z`, `2025-03-30T15:02:34.562Z`

</details>

### `sonoma_lap_time_R1.csv`

| Column | Type | Category | Unit | Description | Confidence |
|--------|------|----------|------|-------------|------------|
| `meta_source` | object | Metadata | N/A | Data source identifier (e.g., Kafka topic). | 🟢 High |
| `meta_time` | object | Metadata | N/A | Time the message was received (reliable for chronological order). | 🟢 High |
| `meta_event` | object | Metadata | N/A | Event identifier (race/event code). | 🟢 High |
| `meta_session` | object | Metadata | N/A | Session identifier (e.g., R1 for Race 1). | 🟢 High |
| `timestamp` | object | Timing | N/A | Time on the ECU (may not be accurate; use meta_time for reliable ordering). | 🟢 High |
| `vehicle_id` | object | Identification | N/A | Vehicle identifier in format GR86-XXX-YYY (XXX=chassis number, YYY=car number). Use chassis number for unique identification. | 🟢 High |
| `outing` | int64 | Metadata | N/A | Outing/session number identifier. | 🟡 Medium |
| `lap` | int64 | Lap Data | N/A | Lap number (may be lost or erroneously reported, e.g., 32768). Use time values and lap distance for accurate lap determination. | 🟢 High |
| `value` | int64 | Timing | N/A | Timestamp value for the event. | 🟡 Medium |
| `expire_at` | float64 | Metadata | N/A | Expiration timestamp (may be unused). | 🔴 Low |

<details>
<summary>Detailed Statistics: sonoma_lap_time_R1.csv</summary>

#### `meta_source`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `kafka:gr-raw`

#### `meta_time`

- **Unique Values:** 1,016
- **Null Values:** 0 (0.0%)
- **Sample Values:** `2025-03-30T20:41:20.639Z`, `2025-03-30T19:45:10.621Z`, `2025-03-30T16:28:57.301Z`, `2025-03-30T15:02:54.795Z`, `2025-03-30T15:02:35.038Z`

#### `meta_event`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `I_R01_2025-03-30`

#### `meta_session`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `R1`

#### `timestamp`

- **Unique Values:** 1,046
- **Null Values:** 0 (0.0%)
- **Sample Values:** `2025-03-30T20:41:20.492Z`, `2025-03-30T19:45:08.998Z`, `2025-03-30T16:28:51.258Z`, `2025-03-30T15:02:54.012Z`, `2025-03-30T15:02:34.561Z`

⚠️ **Known Issues:**
  - [HIGH] ECU time may not be accurate; use meta_time for reliable message ordering.

#### `vehicle_id`

- **Unique Values:** 31
- **Null Values:** 0 (0.0%)
- **Sample Values:** `GR86-002-002`, `GR86-003-017`, `GR86-004-078`, `GR86-006-007`, `GR86-008-113`

⚠️ **Known Issues:**
  - [MEDIUM] Identify vehicles using the unique chassis number (e.g., '004' in GR86-004-78), as the car number ('78') may change.

#### `outing`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Range:** 0.0 to 0.0
- **Mean:** 0.00
- **Sample Values:** `0`

#### `lap`

- **Unique Values:** 28
- **Null Values:** 0 (0.0%)
- **Range:** 0.0 to 32768.0
- **Mean:** 3770.08
- **Sample Values:** `23`, `32768`, `7`, `0`, `26`

⚠️ **Known Issues:**
  - [HIGH] Lap count can be lost or erroneously reported (e.g., 32768); rely on time values and lap distance for accurate lap determination.

#### `value`

- **Unique Values:** 964
- **Null Values:** 0 (0.0%)
- **Range:** 0.0 to 6575023.0
- **Mean:** 384887.44
- **Sample Values:** `113566`, `1399573`, `777088`, `19464`, `780514`

#### `expire_at`

- **Unique Values:** 0
- **Null Values:** 1,046 (100.0%)

</details>

### `sonoma_telemetry_R1.csv`

| Column | Type | Category | Unit | Description | Confidence |
|--------|------|----------|------|-------------|------------|
| `expire_at` | float64 | Metadata | N/A | Expiration timestamp (may be unused). | 🔴 Low |
| `lap` | int64 | Lap Data | N/A | Lap number (may be lost or erroneously reported, e.g., 32768). Use time values and lap distance for accurate lap determination. | 🟢 High |
| `meta_event` | object | Metadata | N/A | Event identifier (race/event code). | 🟢 High |
| `meta_session` | object | Metadata | N/A | Session identifier (e.g., R1 for Race 1). | 🟢 High |
| `meta_source` | object | Metadata | N/A | Data source identifier (e.g., Kafka topic). | 🟢 High |
| `meta_time` | object | Metadata | N/A | Time the message was received (reliable for chronological order). | 🟢 High |
| `original_vehicle_id` | object | Identification | N/A | Original vehicle identifier before any transformations (format GR86-XXX-YYY). | 🟡 Medium |
| `outing` | int64 | Metadata | N/A | Outing/session number identifier. | 🟡 Medium |
| `telemetry_name` | object | Telemetry | N/A | Telemetry parameter name (e.g., Speed, Gear, nmot, ath, etc.). Maps to known telemetry parameters. | 🟢 High |
| `telemetry_value` | float64 | Telemetry | N/A | Telemetry parameter value corresponding to the telemetry_name. Unit depends on the parameter (see telemetry_parameters list). | 🟢 High |
| `timestamp` | object | Timing | N/A | Time on the ECU (may not be accurate; use meta_time for reliable ordering). | 🟢 High |
| `vehicle_id` | object | Identification | N/A | Vehicle identifier in format GR86-XXX-YYY (XXX=chassis number, YYY=car number). Use chassis number for unique identification. | 🟢 High |
| `vehicle_number` | int64 | Identification | N/A | Car number (sticker number, may change; use chassis from vehicle_id instead). | 🟡 Medium |

<details>
<summary>Detailed Statistics: sonoma_telemetry_R1.csv</summary>

#### `expire_at`

- **Unique Values:** 0
- **Null Values:** 27,476,808 (100.0%)

#### `lap`

- **Unique Values:** 26
- **Null Values:** 0 (0.0%)
- **Range:** 1.0 to 26.0
- **Mean:** 14.18
- **Sample Values:** `1`, `2`, `3`, `4`, `5`

⚠️ **Known Issues:**
  - [HIGH] Lap count can be lost or erroneously reported (e.g., 32768); rely on time values and lap distance for accurate lap determination.

#### `meta_event`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `I_R01_2025-03-30`

#### `meta_session`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `R1`

#### `meta_source`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Sample Values:** `kafka:gr-raw`

#### `meta_time`

- **Unique Values:** 577,987
- **Null Values:** 0 (0.0%)
- **Sample Values:** `2025-03-29T21:05:57.014Z`, `2025-03-29T21:05:57.013Z`, `2025-03-29T21:05:56.553Z`, `2025-03-29T21:05:52.184Z`, `2025-03-29T21:05:52.183Z`

#### `original_vehicle_id`

- **Unique Values:** 30
- **Null Values:** 0 (0.0%)
- **Sample Values:** `GR86-002-002`, `GR86-003-017`, `GR86-004-078`, `GR86-006-007`, `GR86-008-113`

⚠️ **Known Issues:**
  - [MEDIUM] Identify vehicles using the unique chassis number (e.g., '004' in GR86-004-78), as the car number ('78') may change.

#### `outing`

- **Unique Values:** 1
- **Null Values:** 0 (0.0%)
- **Range:** 0.0 to 0.0
- **Mean:** 0.00
- **Sample Values:** `0`

#### `telemetry_name`

- **Unique Values:** 9
- **Null Values:** 0 (0.0%)
- **Sample Values:** `accx_can`, `accy_can`, `ath`, `pbrake_r`, `pbrake_f`

#### `telemetry_value`

- **Unique Values:** 39,606
- **Null Values:** 0 (0.0%)
- **Range:** -479.6 to 7952.0
- **Mean:** 95.83
- **Sample Values:** `0.081`, `-0.01`, `24.9`, `0.0`, `3.0`

#### `timestamp`

- **Unique Values:** 3,492,240
- **Null Values:** 0 (0.0%)
- **Sample Values:** `2025-03-27T11:31:25.715Z`, `2025-03-27T11:31:25.671Z`, `2025-03-27T11:31:25.627Z`, `2025-03-27T11:31:25.583Z`, `2025-03-27T11:31:25.539Z`

⚠️ **Known Issues:**
  - [HIGH] ECU time may not be accurate; use meta_time for reliable message ordering.

#### `vehicle_id`

- **Unique Values:** 30
- **Null Values:** 0 (0.0%)
- **Sample Values:** `GR86-002-002`, `GR86-003-017`, `GR86-004-078`, `GR86-006-007`, `GR86-008-113`

⚠️ **Known Issues:**
  - [MEDIUM] Identify vehicles using the unique chassis number (e.g., '004' in GR86-004-78), as the car number ('78') may change.

#### `vehicle_number`

- **Unique Values:** 30
- **Null Values:** 0 (0.0%)
- **Range:** 2.0 to 113.0
- **Mean:** 42.98
- **Sample Values:** `2`, `17`, `78`, `7`, `113`

</details>

---

## Known Issues & Warnings

### 🔴 `timestamp`

ECU time may not be accurate; use meta_time for reliable message ordering.

### 🔴 `lap`

Lap count can be lost or erroneously reported (e.g., 32768); rely on time values and lap distance for accurate lap determination.

### 🟡 `vehicle_id`

Identify vehicles using the unique chassis number (e.g., '004' in GR86-004-78), as the car number ('78') may change.

---

## Data Relationships

### Linking Fields

**Vehicle Id Links:**
  - All telemetry and lap files use vehicle_id to link records
  - Results files use NUMBER or vehicle_id to identify vehicles

**Lap Number Links:**
  - Lap time files link to sector analysis files via lap numbers
  - Best lap files aggregate data from lap time files

**Timestamp Links:**
  - meta_time can be used to synchronize data across telemetry files
  - Weather data can be linked via timestamp to race events

### Sector Mapping

Intermediate timing points map to track sectors as follows:

| Timing Point | Sector |
|---------------|--------|
| `IM1a` | S1.a |
| `IM1` | S1.b |
| `IM2a` | S2.a |
| `IM2` | S2.b |
| `IM3a` | S3.a |
| `FL` | S3.b |

---

## Usage Notes

### Confidence Levels

- **🟢 High Confidence:** Description based on clear patterns, known documentation, or obvious naming conventions
- **🟡 Medium Confidence:** Description inferred from reasonable patterns and data analysis
- **🔴 Low Confidence:** Generic description based primarily on column name; may need manual verification

### Recommendations

1. Use `meta_time` instead of `timestamp` for reliable chronological ordering
2. Use chassis number (middle part of `vehicle_id`) for unique vehicle identification
3. Validate lap numbers and filter out anomalous values (e.g., 32768)
4. Cross-reference telemetry parameters with known parameter list above
5. Use sector mapping to understand intermediate timing point locations
