# 🏁 GR Cup Hackathon: Data Summary & Next Steps

## 📊 Data Summary

### **What You Have**

#### **Race Data (Both Races 1 & 2)**
- **31 cars** per race
- **Race results**: Final positions, total times, fastest laps, gaps, classifications
- **Lap-by-lap timing**: ~1,000+ records per race
  - Lap times in **milliseconds** (convert to seconds: divide by 1000)
  - Start/end times per lap
  - All 31 vehicles covered
  - ⚠️ **Data quality**: Some records have invalid lap numbers (32768) - filter these
- **Sector analysis**: Detailed per-lap sector times with sub-sectors
  - Sector 1 (1,385m): IM1a, IM1
  - Sector 2 (1,422m): IM2a, IM2  
  - Sector 3 (1,225m): IM3a, FL
  - Sector times in MM:SS.mmm format (needs parsing)
  - Includes improvements, top speeds, elapsed times
- **Best laps**: Top 10 laps per driver with lap numbers and averages
- **Weather data**: Air temp, track temp, humidity, wind speed/direction, rain

#### **Telemetry Data**
- **Format**: Long format (one row per parameter per timestamp)
- **Size**: Very large files (>200MB per race) - requires sampling or chunking
- **Coverage**: May not cover all vehicles equally - check distribution
- **11 telemetry parameters**:
  - `speed` (km/h)
  - `nmot` (RPM)
  - `ath` (throttle blade position %)
  - `aps` (accelerator pedal position %)
  - `pbrake_f` / `pbrake_r` (brake pressure, bar)
  - `gear` (current gear)
  - `Steering_Angle` (degrees)
  - `accx_can` / `accy_can` (longitudinal/lateral acceleration, G's)
  - `VBOX_Long_Minutes` / `VBOX_Lat_Min` (GPS coordinates)
  - `Laptrigger_lapdist_dls` (distance from start/finish, meters)
- **Time fields**: Use `meta_time` for reliable ordering (not `timestamp`)

#### **Vehicle Identification**
- **Format**: `GR86-XXX-YYY` (e.g., `GR86-002-002`)
  - **XXX**: Chassis number (use for unique identification)
  - **YYY**: Car number (may change, less reliable)

#### **Track Information**
- **Sonoma Raceway**: 2.505 miles (4,031.38m)
- **Sectors**: S1=1,385m | S2=1,422m | S3=1,225m
- **Sub-sectors**: Maps to track map (IM1a=S1.a, IM1=S1.b, etc.)
- **Pit lane**: 45 seconds @ 50kph

#### **Data Quality Notes**
- ⚠️ Invalid lap numbers: Filter out lap = 32768
- ⚠️ Timestamp accuracy: Use `meta_time` instead of `timestamp`
- ⚠️ Telemetry size: Files are very large - use chunking or sampling
- ⚠️ Data format: Telemetry is long format - needs pivoting for analysis

---

## 🎯 Recommended Approach: Real-Time Strategy Tool

Based on the hackathon requirements and your data, I recommend building a **Real-Time Analytics & Strategy Tool**.

### **Why This Approach?**

1. ✅ **Matches hackathon focus**: The organizers specifically highlighted interest in real-time analytics
2. ✅ **High practical value**: Actually useful for race engineers
3. ✅ **Showcases technical skills**: Combines data engineering, analysis, and visualization
4. ✅ **Incremental development**: Can build MVP quickly, then add features

### **Core Features**

#### **MVP (Minimum Viable Product)**
1. **Tire Degradation Detection**
   - Analyze lap time progression
   - Detect speed/brake pattern changes
   - Visualize degradation curves

2. **Basic Pit Strategy Calculator**
   - Calculate optimal pit windows
   - Compare pit now vs. later scenarios
   - Account for pit lane time (45s)

3. **Sector Performance Dashboard**
   - Sector time comparison
   - Identify weak sectors
   - Track improvements over race

4. **Simple Alert System**
   - "Tire degradation detected"
   - "Optimal pit window: Laps 8-12"

#### **Full Features (If Time Permits)**
1. **Undercut/Overtake Detection**
   - Position tracking over time
   - Gap analysis
   - Overtaking opportunity alerts

2. **Multi-Car Comparison**
   - Compare your car vs. competitors
   - Sector-by-sector deltas
   - Strategy comparison

3. **Real-Time Simulation**
   - Simulate race scenarios
   - "What-if" pit strategy analysis
   - Fuel load effects

---

## 🛠️ Technical Implementation Plan

### **Step 1: Data Pipeline** (3-4 hours)

```python
# Load and merge data
- Load race results (semicolon delimited)
- Load lap timing data (comma delimited)
  - Filter invalid lap numbers (32768)
  - Convert lap times from milliseconds to seconds
  - Extract chassis numbers from vehicle_id
- Load sector analysis (semicolon delimited)
  - Parse sector times from MM:SS.mmm format
- Load telemetry data (sample or chunk - files are large!)
  - Pivot from long to wide format
  - Filter by vehicle_id if needed
- Merge datasets on vehicle_id and meta_time
- Create sector-based segments using distance markers
```

**Key Tasks**:
- Parse CSV files (watch for semicolon delimiters in results files!)
- Handle lap number anomalies (32768 = invalid)
- Convert lap times: `df['lap_time_seconds'] = df['value'] / 1000`
- Parse sector times: Convert MM:SS.mmm to seconds
- Align telemetry timestamps with lap timing using `meta_time`
- Extract sector boundaries from `Laptrigger_lapdist_dls` or GPS coordinates
- Handle large telemetry files: Use `chunksize` parameter or sample by vehicle_id

### **Step 2: Analysis Engine** (3-4 hours)

```python
# Core analysis functions
- calculate_tire_degradation(lap_times)
- detect_pit_stops(lap_times, position_changes)
- optimize_pit_strategy(current_lap, tire_wear, gap_to_competitor)
- compare_sectors(driver_data, reference_data)
```

**Key Metrics**:
- **Tire degradation**: Rolling average of lap time increase
- **Sector consistency**: Standard deviation of sector times
- **Pit strategy**: Time loss vs. position gain trade-off

### **Step 3: Visualization Dashboard** (3-4 hours)

**Recommended Tool**: **Streamlit** (easiest) or **Dash** (more flexible)

**Dashboard Layout**:
```
┌─────────────────────────────────────────┐
│  Race Position Chart (over time)        │
├─────────────────────────────────────────┤
│  Lap Time Progression     │  Sector Times│
├─────────────────────────────────────────┤
│  Tire Degradation Curve   │  Pit Alerts  │
└─────────────────────────────────────────┘
```

### **Step 4: Strategy Logic** (2-3 hours)

```python
# Pit strategy algorithm
def recommend_pit_stop(current_lap, tire_wear, gap_to_competitor):
    pit_lane_time = 45  # seconds
    tire_degradation_loss = calculate_degradation_loss(tire_wear)
    position_gain = estimate_undercut_benefit(gap_to_competitor)
    
    if tire_degradation_loss > pit_lane_time + position_gain:
        return "PIT NOW"
    elif current_lap in optimal_window:
        return "CONSIDER PITTING"
    else:
        return "STAY OUT"
```

---

## 📁 Project Structure

```
toyota_racing_ds/
├── data/
│   └── Sonoma/
│       ├── Race 1/
│       └── Race 2/
├── src/
│   ├── data_loader.py      # Load and clean data
│   ├── analysis.py         # Core analysis functions
│   ├── strategy.py         # Pit strategy logic
│   └── visualizations.py   # Plotting functions
├── dashboard/
│   └── app.py              # Streamlit/Dash app
├── notebooks/
│   └── exploration.ipynb   # EDA notebooks
├── docs/
│   ├── approach_ideas.md   # This file
│   └── hack_requirements.md
└── requirements.txt
```

---

## 🚀 Quick Start Script

Here's a starter script to get you going:

```python
# quick_start.py
import pandas as pd
import numpy as np
from pathlib import Path

def load_race_data(race_num=1):
    """Load all race data"""
    base_path = Path(f"data/Sonoma/Race {race_num}")
    
    # Load results
    results = pd.read_csv(base_path / "03_Results_Anonymized.CSV", sep=";")
    
    # Load sector analysis
    sectors = pd.read_csv(
        base_path / "23_AnalysisEnduranceWithSections_Race {race_num}_Anonymized.CSV",
        sep=";"
    )
    
    # Load lap timing
    lap_times = pd.read_csv(base_path / f"sonoma_lap_time_R{race_num}.csv")
    
    return results, sectors, lap_times

def analyze_tire_degradation(lap_times_df, vehicle_id):
    """Calculate tire degradation for a vehicle"""
    # Filter vehicle and invalid lap numbers
    vehicle_laps = lap_times_df[
        (lap_times_df['vehicle_id'] == vehicle_id) & 
        (lap_times_df['lap'] != 32768)
    ].copy()
    
    # Sort by meta_time for chronological order
    vehicle_laps = vehicle_laps.sort_values('meta_time')
    
    # Convert lap times from milliseconds to seconds
    vehicle_laps['lap_time_seconds'] = vehicle_laps['value'] / 1000
    
    # Calculate rolling average
    vehicle_laps['rolling_avg'] = vehicle_laps['lap_time_seconds'].rolling(window=5).mean()
    
    # Detect degradation (increasing lap times)
    degradation = vehicle_laps['lap_time_seconds'].diff().rolling(window=3).mean()
    
    return vehicle_laps, degradation

# Example usage
if __name__ == "__main__":
    results, sectors, lap_times = load_race_data(race_num=1)
    print(f"Loaded {len(results)} cars")
    print(f"Loaded {len(sectors)} lap records")
    
    # Analyze first vehicle
    vehicle_id = lap_times['vehicle_id'].iloc[0]
    laps, degradation = analyze_tire_degradation(lap_times, vehicle_id)
    print(f"\nTire degradation analysis for {vehicle_id}")
    print(degradation.tail(10))
```

---

## 🎯 Success Criteria

### **MVP Success**
- ✅ Load and visualize race data
- ✅ Detect tire degradation trends
- ✅ Provide basic pit strategy recommendation
- ✅ Interactive dashboard showing key metrics

### **Full Success**
- ✅ Real-time simulation (using historical data)
- ✅ Multi-car comparison
- ✅ Undercut detection
- ✅ Export strategy reports

---

## 💡 Pro Tips

1. **Start Simple**: Focus on lap timing and sector data first - they're cleaner and easier
2. **Handle Data Quality**: Always filter invalid lap numbers (32768) and use `meta_time`
3. **Telemetry Strategy**: Sample telemetry data or process vehicle-by-vehicle due to file size
4. **Use Streamlit**: Fastest way to build interactive dashboards
5. **Focus on Visualization**: Good visuals impress judges more than complex models
6. **Validate Against Results**: Use Race 1 to train, Race 2 to validate
7. **Document Everything**: Clear documentation shows professionalism
8. **Data Format Conversions**: 
   - Lap times: milliseconds → seconds (divide by 1000)
   - Sector times: MM:SS.mmm → seconds (parse and convert)
   - Telemetry: Long format → Wide format (pivot operation)

---

## 📚 Resources

- **Streamlit Docs**: https://docs.streamlit.io/
- **Pandas Time Series**: https://pandas.pydata.org/docs/user_guide/timeseries.html
- **Plotly Charts**: https://plotly.com/python/

---

## 🤔 Key Data Considerations

1. **Telemetry coverage**: 
   - Files are very large (>200MB) - may need sampling/chunking
   - Coverage may be uneven across vehicles - check vehicle_id distribution
   - **Solution**: Process vehicle-by-vehicle or sample strategically

2. **GPS data**: 
   - ✅ Available: `VBOX_Long_Minutes`, `VBOX_Lat_Min` (GPS coordinates)
   - ✅ Available: `Laptrigger_lapdist_dls` (distance from start/finish)
   - **Use case**: Identify sector boundaries, corner locations

3. **Time synchronization**: 
   - Use `meta_time` for reliable chronological ordering
   - Match telemetry `meta_time` to lap timing `meta_time`
   - Both use ISO 8601 format with timezone

4. **Data format conversions**:
   - Lap times: milliseconds → seconds (divide by 1000)
   - Sector times: MM:SS.mmm → seconds (parse and convert)
   - Telemetry: Long format → Wide format (pivot on `telemetry_name`)
   - Vehicle IDs: Extract chassis number from `GR86-XXX-YYY` format

---

## 🎬 Next Steps

1. **Review** this document and `approach_ideas.md`
2. **Choose** your focus (recommend: Real-Time Strategy Tool)
3. **Set up** project structure
4. **Start** with data loading pipeline
5. **Build** MVP dashboard
6. **Iterate** based on what works

Good luck! 🏆

