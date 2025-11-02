#!/usr/bin/env python3
"""
Exploratory Data Analysis for TGRNA GR Cup Racing Data
"""

import pandas as pd
import numpy as np
from pathlib import Path

def explore_data():
    """Comprehensive exploration of the racing data structure"""
    
    base_path = Path("data/Sonoma")
    
    print("="*80)
    print("TGRNA GR CUP DATA EXPLORATION")
    print("="*80)
    
    # Explore Race 1 data
    print("\n" + "="*80)
    print("RACE 1 DATA")
    print("="*80)
    
    # Results file
    print("\n1. Results File:")
    results_r1 = pd.read_csv(base_path / "Race 1" / "03_Results_Anonymized.CSV", sep=";")
    print(f"   Shape: {results_r1.shape}")
    print(f"   Columns: {list(results_r1.columns)}")
    print(f"   Number of cars: {len(results_r1)}")
    print(f"   Top 3 finishers:")
    print(results_r1[['NUMBER', 'POSITION', 'LAPS', 'TOTAL_TIME', 'FL_TIME', 'FL_KPH']].head(3).to_string())
    
    # Lap timing files
    print("\n2. Lap Timing Files:")
    lap_files = {
        'lap_time': 'sonoma_lap_time_R1.csv',
        'lap_start': 'sonoma_lap_start_time_R1.csv',
        'lap_end': 'sonoma_lap_end_time_R1.csv'
    }
    
    lap_time_df = pd.read_csv(base_path / "Race 1" / "sonoma_lap_time_R1.csv")
    
    for name, file in lap_files.items():
        file_path = base_path / "Race 1" / file
        if file_path.exists():
            df = pd.read_csv(file_path)
            print(f"\n   {name} ({file}):")
            print(f"   - Total records: {len(df):,}")
            print(f"   - Columns: {list(df.columns)}")
            print(f"   - Unique vehicles: {df['vehicle_id'].nunique()}")
            
            if name == 'lap_time':
                # Analyze lap time values (in milliseconds)
                valid_laps = df[df['lap'] != 32768]
                print(f"   - Valid lap records: {len(valid_laps):,}")
                print(f"   - Invalid lap records (32768): {len(df[df['lap'] == 32768])}")
                print(f"   - Lap time range: {df['value'].min():,} to {df['value'].max():,} ms")
                print(f"   - Average lap time: {valid_laps['value'].mean():,.0f} ms ({valid_laps['value'].mean()/1000:.2f} seconds)")
                print(f"   - Vehicle IDs sample: {sorted(df['vehicle_id'].unique())[:5]}")
    
    # Telemetry file
    print("\n3. Telemetry File:")
    telemetry_path = base_path / "Race 1" / "sonoma_telemetry_R1.csv"
    if telemetry_path.exists():
        # Sample telemetry (file is very large)
        print("   Note: Telemetry file is very large (>200MB). Sampling first 100K records...")
        telemetry = pd.read_csv(telemetry_path, nrows=100000)
        print(f"   Shape (sample): {telemetry.shape}")
        print(f"   Columns: {list(telemetry.columns)}")
        print(f"   Unique vehicles in sample: {telemetry['vehicle_id'].nunique()}")
        print(f"   Vehicles in sample: {sorted(telemetry['vehicle_id'].unique())}")
        print(f"   Unique telemetry parameters: {sorted(telemetry['telemetry_name'].unique())}")
        print(f"   Time range: {telemetry['meta_time'].min()} to {telemetry['meta_time'].max()}")
        
        # Count telemetry parameters
        print(f"\n   Telemetry parameter counts (sample):")
        param_counts = telemetry['telemetry_name'].value_counts()
        for param, count in param_counts.items():
            print(f"     {param}: {count:,} records")
        
        # Check data structure
        print(f"\n   Data Format: Long format (one row per parameter per timestamp)")
        print(f"   Vehicle ID format: GR86-XXX-YYY (XXX=chassis, YYY=car number)")
        print(f"   Note: Use 'meta_time' for reliable chronological ordering, not 'timestamp'")
    
    # Analysis with sections
    print("\n4. Analysis with Sections:")
    sections_path = base_path / "Race 1" / "23_AnalysisEnduranceWithSections_Race 1_Anonymized.CSV"
    if sections_path.exists():
        sections = pd.read_csv(sections_path, sep=";")
        print(f"   Total records: {len(sections):,}")
        print(f"   Columns: {list(sections.columns)}")
        print(f"   Unique car numbers: {sections['NUMBER'].nunique()}")
        print(f"   Lap range: {sections[' LAP_NUMBER'].min()} to {sections[' LAP_NUMBER'].max()}")
        print(f"   Sample data (first 5 rows):")
        print(sections.iloc[:5, [0, 2, 6, 8, 10, 3]].to_string())
        
        # Check for sub-sectors
        sub_sector_cols = [col for col in sections.columns if 'IM' in col or 'INT' in col]
        if sub_sector_cols:
            print(f"\n   Sub-sector columns found: {sub_sector_cols[:8]}...")
            print(f"   (These map to track map sectors: IM1a=S1.a, IM1=S1.b, IM2a=S2.a, etc.)")
    
    # Best laps
    print("\n5. Best 10 Laps by Driver:")
    best_laps_path = base_path / "Race 1" / "99_Best 10 Laps By Driver_Race 1_Anonymized.CSV"
    if best_laps_path.exists():
        best_laps = pd.read_csv(best_laps_path, sep=";")
        print(f"   Shape: {best_laps.shape}")
        print(f"   Columns: {list(best_laps.columns)}")
        print(f"   Sample:")
        print(best_laps[['NUMBER', 'VEHICLE', 'BESTLAP_1', 'BESTLAP_1_LAPNUM', 'AVERAGE']].head(5).to_string())
    
    # Weather data
    print("\n6. Weather Data:")
    weather_path = base_path / "Race 1" / "26_Weather_Race 1_Anonymized.CSV"
    if weather_path.exists():
        weather = pd.read_csv(weather_path, sep=";")
        print(f"   Records: {len(weather)}")
        print(f"   Columns: {list(weather.columns)}")
        print(f"   Time range: {weather['TIME_UTC_STR'].min()} to {weather['TIME_UTC_STR'].max()}")
        print(f"   Temperature range: {weather['AIR_TEMP'].min():.1f}°C to {weather['AIR_TEMP'].max():.1f}°C")
        print(f"   Track temp range: {weather['TRACK_TEMP'].min():.1f}°C to {weather['TRACK_TEMP'].max():.1f}°C")
        print(f"   Sample:")
        print(weather[['TIME_UTC_STR', 'AIR_TEMP', 'TRACK_TEMP', 'WIND_SPEED', 'RAIN']].head(3).to_string())
    
    # Race 2 comparison
    print("\n" + "="*80)
    print("RACE 2 DATA (Quick Check)")
    print("="*80)
    
    results_r2 = pd.read_csv(base_path / "Race 2" / "03_Results_Anonymized.CSV", sep=";")
    print(f"   Number of cars: {len(results_r2)}")
    print(f"   Top 3 finishers:")
    print(results_r2[['NUMBER', 'POSITION', 'LAPS', 'TOTAL_TIME', 'FL_TIME', 'FL_KPH']].head(3).to_string())
    
    # Data quality notes
    print("\n" + "="*80)
    print("DATA QUALITY NOTES")
    print("="*80)
    print("""
    Important Data Anomalies:
    - Lap count field may contain invalid values (32768) - rely on timestamps instead
    - Timestamp field (ECU time) may be inaccurate - use 'meta_time' for chronological order
    - Vehicle identification: Use chassis number (middle part of vehicle_id) for unique tracking
    - Telemetry is in long format - needs pivoting for analysis
    - Lap times are in milliseconds - convert to seconds for analysis
    - Telemetry coverage: May not cover all vehicles equally (check vehicle_id distribution)
    """)
    
    print("\n" + "="*80)
    print("TRACK INFORMATION")
    print("="*80)
    print("""
    Circuit: Sonoma Raceway
    Length: 2.505 miles (4,031.38m)
    Sector 1: 1,385m
    Sector 2: 1,422m  
    Sector 3: 1,225m
    Pit lane time @ 50kph: 45 seconds
    
    Sub-sectors (from track map):
    - IM1a, IM1 (Sector 1)
    - IM2a, IM2 (Sector 2)
    - IM3a, FL (Sector 3)
    """)
    
    print("\n" + "="*80)
    print("SUMMARY")
    print("="*80)
    print("""
    Available Data:
    ✅ Race results (31 cars, positions, times, best laps)
    ✅ Lap-by-lap timing data (all vehicles, ~1000+ records per race)
    ✅ Detailed sector analysis (per-lap sector times with sub-sectors)
    ✅ High-frequency telemetry (speed, throttle, brake, steering, GPS, etc.)
    ✅ Weather data (temperature, humidity, wind, rain)
    ✅ Best 10 laps per driver with lap numbers
    ✅ Multiple vehicles across Race 1 and Race 2
    
    Data Format Notes:
    - Telemetry: Long format (one row per parameter per timestamp)
    - Lap times: Milliseconds (convert to seconds: divide by 1000)
    - Sector times: MM:SS.mmm format (needs parsing)
    - Vehicle IDs: GR86-XXX-YYY format (use XXX for unique identification)
    """)

if __name__ == "__main__":
    explore_data()

