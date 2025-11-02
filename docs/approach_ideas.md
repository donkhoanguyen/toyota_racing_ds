# 🏁 GR Cup Hackathon: Approach Ideas & Recommendations

## 📊 Data Overview

Based on actual data exploration, here's what you have:

### **Race Data (Both Races 1 & 2)**
- **31 cars** per race
- **Race results**: positions, total times, fastest laps, gaps, classifications
- **Lap-by-lap timing**: ~1,000+ records per race
  - Lap times in **milliseconds** (convert: divide by 1000)
  - Start/end times per lap
  - All 31 vehicles covered
  - ⚠️ **Data quality**: Some lap records have invalid lap numbers (32768) - filter these out
- **Sector analysis**: Detailed per-lap sector times with sub-sectors
  - Sector 1 (1,385m) with sub-sectors IM1a, IM1
  - Sector 2 (1,422m) with sub-sectors IM2a, IM2
  - Sector 3 (1,225m) with sub-sectors IM3a, FL
  - Sector times in MM:SS.mmm format (needs parsing)
  - Includes improvements, top speeds, elapsed times
- **Best 10 laps** per driver with lap numbers and averages
- **Weather data**: Air temp, track temp, humidity, wind speed/direction, rain

### **Telemetry Data**
- **Format**: Long format (one row per parameter per timestamp)
- **Size**: Very large files (>200MB per race) - requires sampling/chunking
- **Coverage**: May not cover all vehicles equally (check distribution)
- **Parameters available**:
  - `speed` (km/h)
  - `nmot` (RPM)
  - `ath` (throttle blade position %)
  - `aps` (accelerator pedal position %)
  - `pbrake_f` / `pbrake_r` (brake pressure in bar)
  - `gear` (current gear)
  - `Steering_Angle` (degrees)
  - `accx_can` / `accy_can` (longitudinal/lateral acceleration in G's)
  - `VBOX_Long_Minutes` / `VBOX_Lat_Min` (GPS coordinates)
  - `Laptrigger_lapdist_dls` (distance from start/finish in meters)
- **Time fields**: 
  - ⚠️ Use `meta_time` for reliable chronological ordering
  - `timestamp` (ECU time) may be inaccurate

### **Vehicle Identification**
- **Format**: `GR86-XXX-YYY` (e.g., `GR86-002-002`)
  - **XXX**: Chassis number (use this for unique identification)
  - **YYY**: Car number (may change, less reliable)
- **Recommendation**: Extract chassis number from vehicle_id for consistent tracking

### **Track Information**
- **Circuit**: Sonoma Raceway
- **Length**: 4,031.38m (2.505 miles)
- **Sector lengths**: S1=1,385m, S2=1,422m, S3=1,225m
- **Pit lane time**: 45 seconds @ 50kph
- **Sub-sectors**: Maps to track map sectors (IM1a=S1.a, IM1=S1.b, etc.)

---

## 🎯 Recommended Approaches (Ranked by Feasibility & Impact)

### **1. Real-Time Analytics & Strategy Tool** ⭐ **RECOMMENDED**

**Why**: Matches the hackathon's special interest area and has high practical value.

**Core Features**:
- **Live race simulation** using telemetry data
- **Pit stop strategy optimizer**: Calculate optimal pit windows based on:
  - Tire degradation (speed/brake pattern analysis)
  - Gap to competitors
  - Pit lane time (45s) + sector time comparisons
  - Undercut/overcut opportunities
- **Real-time alerts**:
  - "Pit window opening in 3 laps"
  - "Tire degradation detected - pit recommended"
  - "Undercut opportunity: +2 positions if you pit now"
- **Sector performance comparison**: Real-time sector time deltas vs. competitors
- **Overtaking potential**: Identify DRS zones and closing speed analysis

**Technical Approach**:
1. **Data Pipeline**:
   - Load and pivot telemetry from long to wide format
   - Filter invalid lap numbers (32768)
   - Convert lap times from milliseconds to seconds
   - Parse sector times from MM:SS.mmm format
   - Merge telemetry with lap timing using vehicle_id and meta_time
   
2. **Tire Degradation Analysis**:
   - Calculate rolling averages of lap times
   - Detect speed/brake pattern changes over laps
   - Identify decreasing minimum speeds in corners
   - Track lap time degradation trends

3. **Pit Strategy Model**:
   - Calculate optimal pit windows: `pit_window = f(lap_number, tire_wear, gap_to_competitor, pit_lane_time)`
   - Compare pit now vs. later scenarios
   - Account for pit lane time (45s) and sector time deltas
   - Detect undercut/overcut opportunities

4. **Dashboard** (Streamlit recommended):
   - Live race position chart (simulated from historical data)
   - Sector time heatmap
   - Lap time progression with degradation indicators
   - Strategy timeline visualization
   - Alert system (pit window alerts, degradation warnings)

**Data Needed**:
- ✅ Telemetry (speed, brake patterns for tire wear) - **Note**: May need to sample or chunk large files
- ✅ Sector times from analysis file
- ✅ Lap timing data (all vehicles)
- ✅ Race results for validation
- ✅ Weather data (optional, for context)

**Data Challenges**:
- ⚠️ Telemetry files are very large - consider sampling or chunking
- ⚠️ Telemetry coverage may be uneven across vehicles
- ⚠️ Need to handle invalid lap numbers (32768)
- ⚠️ Need to pivot telemetry from long to wide format for analysis

**Difficulty**: Medium-High | **Impact**: Very High

---

### **2. Driver Training & Insights Dashboard**

**Why**: Helps drivers improve by identifying weaknesses.

**Core Features**:
- **Sector-by-sector comparison**: Compare driver's best vs. competitors' best
- **Corner analysis**: Identify slow corners (brake/throttle analysis)
- **Consistency metrics**: Standard deviation of sector times
- **Throttle/brake optimization**: Show where driver is:
  - Braking too early/late
  - Not using full throttle
  - Losing time in specific sectors
- **Comparison tool**: "You're losing 0.3s in Sector 2 vs. leader"

**Technical Approach**:
1. **Sector Extraction**:
   - Use `Laptrigger_lapdist_dls` (distance from start/finish) to identify sector boundaries
   - Or use GPS coordinates (`VBOX_Long_Minutes`, `VBOX_Lat_Min`) with track map
   - Match telemetry timestamps to sector times from analysis file

2. **Metrics Calculation**:
   - Minimum speed in corners (from speed telemetry)
   - Time spent at full throttle (% from `ath` or `aps`)
   - Brake application points (`pbrake_f`, `pbrake_r` > threshold)
   - Consistency: Standard deviation of sector times
   - Throttle/brake trace analysis per sector

3. **Visualizations**:
   - Sector time radar chart (compare driver vs. competitors)
   - Throttle/brake trace overlay (time-series)
   - Speed trace comparison (lap overlay)
   - Consistency histogram (sector time distribution)
   - Corner-by-corner analysis (using GPS/distance markers)

**Data Needed**:
- ✅ Telemetry (all parameters) - **Note**: May need to filter by vehicle_id
- ✅ Sector times from analysis file (already parsed)
- ✅ GPS coordinates (`VBOX_Long_Minutes`, `VBOX_Lat_Min`)
- ✅ Distance markers (`Laptrigger_lapdist_dls`)

**Data Challenges**:
- ⚠️ Telemetry files are very large - process vehicle-by-vehicle
- ⚠️ Need to match telemetry timestamps to sector boundaries
- ⚠️ GPS coordinates need proper parsing (degrees format)

**Difficulty**: Medium | **Impact**: High

---

### **3. Post-Event Race Analysis Tool**

**Why**: Reveals tactical decisions and key moments.

**Core Features**:
- **Key moment detection**:
  - Overtakes (position changes)
  - Pit stop undercuts (position gains after pit)
  - Strategy shifts (when faster cars pit)
  - Incidents (sudden speed drops, unusual lap times)
- **Race pace analysis**: Average lap time by stint
- **Tire degradation modeling**: Lap time degradation over stint
- **Race summary report**: PDF generation with:
  - Key moments timeline
  - Strategy comparison
  - Sector performance analysis

**Technical Approach**:
1. **Position Tracking**:
   - Build position over time from lap timing data
   - Use `meta_time` for chronological ordering
   - Filter invalid lap numbers (32768)
   - Match car numbers to vehicle IDs

2. **Anomaly Detection**:
   - Large gaps in lap times (pit stops): Detect lap times > 2x average
   - Position changes: Track position deltas between laps
   - Sector time spikes: Identify outliers in sector times
   - Incidents: Sudden speed drops in telemetry

3. **Visualizations**:
   - Race position chart over time (line chart)
   - Lap time scatter plot (lap number vs. lap time)
   - Pit stop timing visualization (mark pit stops)
   - Sector time heatmap (lap x sector)
   - Key moments timeline

**Data Needed**:
- ✅ Race results (for final positions)
- ✅ Lap timing data (for position tracking)
- ✅ Sector analysis (for sector performance)
- ✅ Telemetry (optional, for incident detection)

**Data Challenges**:
- ⚠️ Need to convert lap times from milliseconds to seconds
- ⚠️ Need to parse sector times from MM:SS.mmm format
- ⚠️ Position tracking may need to match car numbers to vehicle IDs

**Difficulty**: Low-Medium | **Impact**: Medium-High

---

### **4. Pre-Event Prediction Model**

**Why**: Uses historical data to forecast race outcomes.

**Core Features**:
- **Qualifying prediction**: Based on:
  - Practice lap times
  - Historical performance
  - Sector consistency
- **Race pace prediction**: Expected lap times accounting for:
  - Tire degradation
  - Fuel load effects
  - Track evolution
- **Strategy recommendation**: Optimal pit stop windows

**Technical Approach**:
1. Use Race 1 data to train models
2. Predict Race 2 outcomes:
   - Qualifying positions
   - Race pace
   - Tire degradation curves
3. Validate against Race 2 actual results

**Data Needed**:
- ✅ Both Race 1 and Race 2 data
- ✅ Practice/qualifying data (if available)

**Difficulty**: High | **Impact**: Medium (if accurate)

---

### **5. Wildcard: Tire Degradation & Fuel Consumption Model**

**Why**: Unique insight combining telemetry with strategy.

**Core Features**:
- **Tire degradation detection**: Analyze speed/brake patterns over laps
- **Fuel consumption estimate**: Based on throttle usage and lap times
- **Optimal pit window**: Balance tire wear vs. fuel load
- **Visualization**: Tire degradation curves, fuel burn rates

**Technical Approach**:
1. Analyze telemetry for tire wear indicators:
   - Decreasing minimum speeds in corners
   - Increasing brake distances
   - Lap time degradation
2. Model fuel consumption from throttle traces
3. Optimize pit strategy given constraints

**Difficulty**: Medium-High | **Impact**: High (if accurate)

---

## 🛠️ Technical Stack Recommendations

### **Data Processing**
- **Python** with pandas for data manipulation
- **NumPy** for numerical computations
- **Scipy** for signal processing (smooth telemetry data)

### **Visualization**
- **Streamlit** (easiest) or **Dash** (more flexible) for interactive dashboards
- **Plotly** for interactive charts
- **Matplotlib/Seaborn** for static visualizations

### **Models** (if needed)
- **Scikit-learn** for regression/classification
- **XGBoost** for time series prediction
- Simple linear/logistic models for pit strategy

### **Data Storage**
- **Parquet** format for efficient telemetry storage
- **SQLite** for structured race data

---

## 📝 Implementation Roadmap

### **Phase 1: Data Pipeline (Day 1)**
1. ✅ Data exploration (done)
2. Load and clean all data files
3. Merge telemetry with lap timing
4. Create sector-based telemetry segments
5. Build data validation checks

### **Phase 2: Core Features (Day 2)**
1. Implement pit strategy calculator
2. Build sector time comparison
3. Create telemetry analysis functions
4. Develop key moment detection

### **Phase 3: Visualization (Day 3)**
1. Build interactive dashboard
2. Create visualizations
3. Add real-time simulation (using historical data)
4. Polish UI/UX

### **Phase 4: Documentation & Demo (Day 4)**
1. Write usage guide
2. Create demo video/walkthrough
3. Document approach and insights

---

## 🎯 **My Top Recommendation**

**Go with Option #1: Real-Time Analytics & Strategy Tool**

**Why**:
1. ✅ Matches hackathon's special interest
2. ✅ High practical value for race engineers
3. ✅ Combines multiple data sources effectively
4. ✅ Demonstrates technical skills
5. ✅ Can be built incrementally (MVP → full features)

**MVP Features** (Minimum Viable Product):
- Load Race 1 telemetry data
- Calculate tire degradation indicators
- Basic pit strategy recommendation
- Simple dashboard showing:
  - Lap times over race
  - Sector performance
  - Pit stop alerts

**Full Features** (If time permits):
- Real-time simulation (using historical data)
- Undercut/overcut detection
- Multi-car comparison
- Export strategy report

---

## 💡 Quick Wins to Get Started

1. **Load and clean lap timing data**:
   - Filter invalid lap numbers (32768)
   - Convert lap times from milliseconds to seconds
   - Extract chassis numbers from vehicle_id

2. **Parse sector times**:
   - Parse MM:SS.mmm format to seconds
   - Calculate sector improvements
   - Visualize sector time progression

3. **Sample telemetry data**:
   - Load first N rows or sample by vehicle_id
   - Pivot from long to wide format
   - Merge with lap timing data

4. **Visualize lap time progression**:
   - Plot lap times over race
   - Identify tire degradation trends
   - Compare sector performance

5. **Build simple pit strategy**:
   - Calculate rolling average of lap times
   - Detect when lap time increases by X seconds
   - Account for pit lane time (45s)

**Start Simple**: Focus on lap timing and sector data first - they're cleaner and easier to work with. Telemetry can be added later for deeper analysis.

**Data Processing Tips**:
- Use `pd.read_csv()` with `chunksize` parameter for large telemetry files
- Filter invalid lap numbers: `df[df['lap'] != 32768]`
- Convert lap times: `df['lap_time_seconds'] = df['value'] / 1000`
- Use `meta_time` for chronological ordering, not `timestamp`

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
   - Account for timezone differences if needed

4. **Lap detection**: 
   - Use `Laptrigger_lapdist_dls` crossing zero for lap boundaries
   - Or use lap timing data directly (more reliable)
   - Filter invalid lap numbers (32768)

5. **Data format conversions**:
   - Lap times: milliseconds → seconds (divide by 1000)
   - Sector times: MM:SS.mmm → seconds (parse and convert)
   - Telemetry: Long format → Wide format (pivot on `telemetry_name`)
   - Vehicle IDs: Extract chassis number from `GR86-XXX-YYY` format

---

Good luck with the hackathon! 🏆

