# 🏁 Real-Time Analytics: Data Flow Architecture

## Conceptual Overview

**"Real-Time" = Simulated Real-Time**  
We're replaying historical Race 1/2 data as if it's happening live, processing it through a race engineer's dashboard.

---

## 📊 Data Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                    RAW DATA SOURCES                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐        │
│  │ Lap Timing   │  │ Telemetry    │  │ Sector Times │        │
│  │ (CSV)        │  │ (CSV)        │  │ (CSV)        │        │
│  │              │  │              │  │              │        │
│  │ 1,046 laps   │  │ >200MB       │  │ 669 records  │        │
│  │ milliseconds │  │ long format  │  │ MM:SS.mmm    │        │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘        │
│         │                 │                  │                 │
└─────────┼─────────────────┼──────────────────┼─────────────────┘
          │                 │                  │
          ▼                 ▼                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                    DATA PIPELINE (ETL)                          │
│                                                                 │
│  1. Load & Clean                                                │
│     ├─ Filter invalid laps (32768)                             │
│     ├─ Convert lap times: ms → seconds                          │
│     ├─ Parse sector times: MM:SS.mmm → seconds                 │
│     ├─ Pivot telemetry: long → wide format                      │
│     └─ Extract chassis numbers from vehicle_id                  │
│                                                                 │
│  2. Merge & Align                                               │
│     ├─ Join on vehicle_id + meta_time                          │
│     ├─ Match telemetry to lap timing                           │
│     └─ Sync sector times with lap timing                        │
│                                                                 │
│  3. Time-Series Processing                                      │
│     ├─ Sort by meta_time (chronological)                       │
│     ├─ Group by vehicle_id + lap                                │
│     └─ Calculate rolling metrics                                │
│                                                                 │
└─────────┬───────────────────────────────────────────────────────┘
          │
          ▼
┌─────────────────────────────────────────────────────────────────┐
│                    ANALYSIS ENGINE                               │
│                                                                 │
│  ┌──────────────────────────────────────────┐                  │
│  │ Tire Degradation Calculator              │                  │
│  │  • Rolling avg of lap times              │                  │
│  │  • Detect increasing lap times           │                  │
│  │  • Calculate degradation rate             │                  │
│  └──────────────────────────────────────────┘                  │
│                                                                 │
│  ┌──────────────────────────────────────────┐                  │
│  │ Pit Strategy Optimizer                   │                  │
│  │  • Compare pit now vs later              │                  │
│  │  • Account for pit lane time (45s)       │                  │
│  │  • Calculate undercut/overcut benefit    │                  │
│  └──────────────────────────────────────────┘                  │
│                                                                 │
│  ┌──────────────────────────────────────────┐                  │
│  │ Sector Performance Analyzer              │                  │
│  │  • Compare sectors vs competitors        │                  │
│  │  • Identify weak sectors                │                  │
│  │  • Track improvements                    │                  │
│  └──────────────────────────────────────────┘                  │
│                                                                 │
│  ┌──────────────────────────────────────────┐                  │
│  │ Position Tracker                         │                  │
│  │  • Track position over time              │                  │
│  │  • Calculate gaps to competitors         │                  │
│  │  • Detect position changes              │                  │
│  └──────────────────────────────────────────┘                  │
│                                                                 │
└─────────┬───────────────────────────────────────────────────────┘
          │
          ▼
┌─────────────────────────────────────────────────────────────────┐
│                    ALERT SYSTEM                                  │
│                                                                 │
│  Rules Engine:                                                  │
│  • IF lap_time > rolling_avg + 2s → "Tire degradation!"        │
│  • IF degradation_loss > pit_time → "Pit window opening!"      │
│  • IF gap_to_competitor closing → "Undercut opportunity!"     │
│  • IF sector_time > best + 0.5s → "Sector loss detected!"     │
│                                                                 │
└─────────┬───────────────────────────────────────────────────────┘
          │
          ▼
┌─────────────────────────────────────────────────────────────────┐
│                    REAL-TIME DASHBOARD                          │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │ 📊 Race Position Chart (over time)                        │  │
│  │    Shows: Position of all cars as race progresses         │  │
│  └──────────────────────────────────────────────────────────┘  │
│  ┌──────────────────────┬──────────────────────────────────┐  │
│  │ 📈 Lap Time Progression│  📍 Sector Performance        │  │
│  │    Shows: Tire degradation│    Shows: Sector deltas      │  │
│  │    trend over laps       │    vs competitors             │  │
│  └──────────────────────┴──────────────────────────────────┘  │
│  ┌──────────────────────┬──────────────────────────────────┐  │
│  │ 🔔 Alerts & Strategy │  ⚡ Key Metrics                   │  │
│  │    Shows: Pit alerts │    Shows: Gaps, times, positions  │  │
│  │    recommendations   │    current status                 │  │
│  └──────────────────────┴──────────────────────────────────┘  │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🔄 How It Works Step-by-Step (Example Race)

### **Scenario: Race Engineer monitoring Car #46 (Race Leader)**

#### **Time: Lap 10**

**1. Data Ingestion:**
```
Lap Timing Data:
  vehicle_id: GR86-002-046
  lap: 10
  meta_time: 2025-03-29T21:30:00.000Z
  value: 112289 (milliseconds)
  
Sector Times:
  NUMBER: 46
  LAP_NUMBER: 10
  S1: 38.601 seconds
  S2: 38.034 seconds
  S3: 38.240 seconds
```

**2. Processing:**
```python
# Convert lap time
lap_time_seconds = 112289 / 1000 = 112.289 seconds

# Calculate rolling average (last 5 laps)
rolling_avg = [112.5, 112.3, 112.1, 112.0, 112.289] = 112.24s

# Detect degradation
if lap_time > rolling_avg + 0.5s:
    degradation_detected = True
```

**3. Analysis:**
```python
# Tire degradation calculation
degradation_rate = (112.289 - 112.0) / 5  # 0.058s per lap

# Pit strategy calculation
if degradation_rate > 0.05:  # 0.05s per lap
    pit_window_opening = True
    optimal_pit_lap = current_lap + 3  # Lap 13
```

**4. Alert Generation:**
```
🔔 ALERT: Tire degradation detected!
   • Current lap time: 112.289s (vs avg: 112.24s)
   • Degradation rate: +0.058s per lap
   • Recommendation: Consider pit window Lap 13-15
```

**5. Dashboard Update:**
- Lap time chart: Shows upward trend
- Position chart: Shows car maintaining P1
- Alert panel: Displays pit recommendation
- Sector comparison: Shows Sector 2 weakness

---

## 🎯 Real-Time Simulation Flow

### **Option 1: Time-Based Replay**
```python
# Simulate race progressing in real-time
for timestamp in sorted_timestamps:
    # Process all data up to this timestamp
    current_data = data[data['meta_time'] <= timestamp]
    
    # Run analysis
    alerts = analyze(current_data)
    
    # Update dashboard
    dashboard.update(alerts, current_data)
    
    # Wait (or fast-forward)
    time.sleep(0.1)  # 0.1s = 10x speed
```

### **Option 2: Lap-by-Lap Processing**
```python
# Process lap by lap
for lap_num in range(1, max_laps + 1):
    # Get all data for this lap
    lap_data = get_lap_data(lap_num)
    
    # Run analysis
    tire_health = calculate_tire_degradation(lap_data)
    pit_strategy = optimize_pit_strategy(lap_data, tire_health)
    
    # Update dashboard
    dashboard.update(lap_num, tire_health, pit_strategy)
```

---

## 📦 Data Structures

### **Processed Lap Data**
```python
{
    'vehicle_id': 'GR86-002-046',
    'chassis': '002',
    'car_number': '46',
    'lap': 10,
    'lap_time_seconds': 112.289,
    'sector_1': 38.601,
    'sector_2': 38.034,
    'sector_3': 38.240,
    'position': 1,
    'gap_to_leader': 0.0,
    'gap_to_next': 0.152,
    'rolling_avg_lap_time': 112.24,
    'degradation_rate': 0.058,
    'tire_age_laps': 10,
    'meta_time': '2025-03-29T21:30:00.000Z'
}
```

### **Alert Structure**
```python
{
    'type': 'pit_window',
    'severity': 'medium',
    'message': 'Pit window opening in 3 laps',
    'recommended_lap': 13,
    'reason': 'Tire degradation rate increasing',
    'data': {
        'current_lap_time': 112.289,
        'avg_lap_time': 112.24,
        'degradation_rate': 0.058
    }
}
```

---

## 🛠️ Technical Implementation

### **Data Pipeline (Python)**
```python
# 1. Load and clean
lap_times = pd.read_csv('sonoma_lap_time_R1.csv')
lap_times = lap_times[lap_times['lap'] != 32768]  # Filter invalid
lap_times['lap_time_sec'] = lap_times['value'] / 1000  # Convert

# 2. Process telemetry (sample/chunk)
telemetry = pd.read_csv('sonoma_telemetry_R1.csv', chunksize=100000)
telemetry_wide = pivot_telemetry(telemetry)  # Long → Wide

# 3. Merge
merged = pd.merge(
    lap_times,
    telemetry_wide,
    on=['vehicle_id', 'meta_time'],
    how='left'
)

# 4. Calculate metrics
merged['rolling_avg'] = merged.groupby('vehicle_id')['lap_time_sec'].rolling(5).mean()
merged['degradation'] = merged.groupby('vehicle_id')['lap_time_sec'].diff()
```

### **Analysis Engine**
```python
def analyze_tire_degradation(vehicle_data):
    """Calculate tire degradation for a vehicle"""
    vehicle_data = vehicle_data.sort_values('meta_time')
    
    # Rolling average
    vehicle_data['rolling_avg'] = vehicle_data['lap_time_sec'].rolling(5).mean()
    
    # Degradation rate
    vehicle_data['degradation_rate'] = vehicle_data['lap_time_sec'].diff()
    
    return vehicle_data

def optimize_pit_strategy(vehicle_data, current_lap):
    """Calculate optimal pit window"""
    degradation_rate = vehicle_data['degradation_rate'].tail(3).mean()
    pit_lane_time = 45  # seconds
    
    if degradation_rate > 0.05:  # 0.05s per lap degradation
        optimal_lap = current_lap + 3
        return {
            'pit_recommended': True,
            'optimal_lap': optimal_lap,
            'reason': f'Tire degradation: {degradation_rate:.3f}s/lap'
        }
    return {'pit_recommended': False}
```

### **Dashboard (Streamlit)**
```python
import streamlit as st
import plotly.express as px

# Load processed data
data = load_processed_data()

# Select vehicle
vehicle = st.selectbox('Select Vehicle', data['vehicle_id'].unique())

# Filter data
vehicle_data = data[data['vehicle_id'] == vehicle]

# Lap time chart
fig = px.line(vehicle_data, x='lap', y='lap_time_sec')
st.plotly_chart(fig)

# Alerts
alerts = generate_alerts(vehicle_data)
for alert in alerts:
    st.warning(alert['message'])
```

---

## 🎬 User Experience Flow

1. **Start Dashboard**: User opens Streamlit app
2. **Select Vehicle**: Choose car to monitor (e.g., Car #46)
3. **Simulate Race**: Click "Start Race Simulation"
4. **Watch Updates**: Dashboard updates lap-by-lap showing:
   - Lap times trending upward (tire degradation)
   - Sector performance comparisons
   - Position changes
   - Alert messages appearing
5. **Make Decisions**: User sees pit recommendations and can simulate "what-if" scenarios

---

## 💡 Key Insights

**What makes it "real-time":**
- Processing data as if it's streaming (even though it's historical)
- Dashboard updates continuously as race progresses
- Alerts appear as conditions are detected
- Engineer can react as if race is happening live

**Value Proposition:**
- Shows what a race engineer sees during a race
- Demonstrates how data informs strategy decisions
- Provides actionable insights, not just visualizations
- Can be used for post-race analysis too

This is essentially building a **race engineer's command center** using historical data!

