"""
Semantic inference module for racing telemetry data.
Infers column descriptions, units, and categories based on patterns, data types, and context.
"""

import re
from typing import Dict, List, Optional, Tuple, Any
from datetime import datetime


# Known telemetry parameters from existing documentation
KNOWN_TELEMETRY_PARAMS = {
    'Speed': {'description': 'Actual vehicle speed.', 'unit': 'km/h', 'category': 'Speed & Drivetrain'},
    'Gear': {'description': 'Current transmission gear selection.', 'unit': 'N/A', 'category': 'Speed & Drivetrain'},
    'nmot': {'description': 'Engine revolutions per minute.', 'unit': 'RPM', 'category': 'Speed & Drivetrain'},
    'ath': {'description': 'Throttle blade position (0% closed, 100% open).', 'unit': '%', 'category': 'Throttle & Braking'},
    'aps': {'description': 'Accelerator pedal position (0% to 100%).', 'unit': '%', 'category': 'Throttle & Braking'},
    'pbrake_f': {'description': 'Front brake pressure.', 'unit': 'bar', 'category': 'Throttle & Braking'},
    'pbrake_r': {'description': 'Rear brake pressure.', 'unit': 'bar', 'category': 'Throttle & Braking'},
    'accx_can': {'description': 'Forward/backward acceleration (+ve = accelerating, -ve = braking).', 'unit': "G's", 'category': 'Acceleration & Steering'},
    'accy_can': {'description': 'Lateral acceleration (+ve = left turn, -ve = right turn).', 'unit': "G's", 'category': 'Acceleration & Steering'},
    'Steering_Angle': {'description': 'Steering wheel angle (0 = straight, +ve = clockwise, -ve = counterclockwise).', 'unit': 'degrees', 'category': 'Acceleration & Steering'},
    'VBOX_Long_Minutes': {'description': 'GPS longitude.', 'unit': 'degrees', 'category': 'Position & Lap Data'},
    'VBOX_Lat_Min': {'description': 'GPS latitude.', 'unit': 'degrees', 'category': 'Position & Lap Data'},
    'Laptrigger_lapdist_dls': {'description': 'Distance from start/finish line.', 'unit': 'meters', 'category': 'Position & Lap Data'},
}

# Sector mapping
SECTOR_MAPPING = {
    'IM1a': 'S1.a', 'IM1': 'S1.b',
    'IM2a': 'S2.a', 'IM2': 'S2.b',
    'IM3a': 'S3.a', 'FL': 'S3.b'
}


def infer_column_description(
    col_name: str,
    dtype: str,
    sample_values: List[Any],
    file_name: str,
    file_context: Optional[Dict] = None
) -> Tuple[str, str, Optional[str], str]:
    """
    Infers column description, unit, category, and confidence level.
    
    Returns:
        (description, category, unit, confidence)
        confidence: 'high', 'medium', or 'low'
    """
    col_lower = col_name.lower().strip()
    
    # Check known telemetry parameters first
    if col_name in KNOWN_TELEMETRY_PARAMS:
        param = KNOWN_TELEMETRY_PARAMS[col_name]
        return (param['description'], param['category'], param['unit'], 'high')
    
    # Metadata fields (high confidence)
    if col_lower.startswith('meta_'):
        if col_lower == 'meta_source':
            return ('Data source identifier (e.g., Kafka topic).', 'Metadata', None, 'high')
        elif col_lower == 'meta_time':
            return ('Time the message was received (reliable for chronological order).', 'Metadata', None, 'high')
        elif col_lower == 'meta_event':
            return ('Event identifier (race/event code).', 'Metadata', None, 'high')
        elif col_lower == 'meta_session':
            return ('Session identifier (e.g., R1 for Race 1).', 'Metadata', None, 'high')
        else:
            return ('Metadata field providing context about the data record.', 'Metadata', None, 'medium')
    
    # Timestamp fields
    if col_lower in ['timestamp', 'time', 'datetime']:
        if col_lower == 'timestamp':
            return ('Time on the ECU (may not be accurate; use meta_time for reliable ordering).', 'Timing', None, 'high')
        elif 'value' in col_lower and 'time' in file_name.lower():
            return ('Timestamp value for the event (lap start/end time).', 'Timing', None, 'high')
        else:
            return ('Timestamp value.', 'Timing', None, 'medium')
    
    # Vehicle identification
    if 'vehicle' in col_lower or 'car' in col_lower:
        if col_lower == 'vehicle_id':
            return ('Vehicle identifier in format GR86-XXX-YYY (XXX=chassis number, YYY=car number). Use chassis number for unique identification.', 'Identification', None, 'high')
        elif col_lower == 'original_vehicle_id':
            return ('Original vehicle identifier before any transformations (format GR86-XXX-YYY).', 'Identification', None, 'medium')
        elif col_lower == 'vehicle_number' or (col_lower.endswith('_number') and 'vehicle' in col_lower):
            return ('Car number (sticker number, may change; use chassis from vehicle_id instead).', 'Identification', None, 'medium')
        else:
            return ('Vehicle-related identifier.', 'Identification', None, 'medium')
    
    # Lap-related fields
    if col_lower == 'lap':
        return ('Lap number (may be lost or erroneously reported, e.g., 32768). Use time values and lap distance for accurate lap determination.', 'Lap Data', None, 'high')
    elif 'lap' in col_lower:
        if 'time' in col_lower:
            if 'start' in file_name.lower():
                return ('Lap start timestamp.', 'Lap Data', None, 'high')
            elif 'end' in file_name.lower():
                return ('Lap end timestamp.', 'Lap Data', None, 'high')
            elif 'best' in col_lower:
                return ('Best lap time for the driver.', 'Lap Data', 'time', 'high')
            else:
                return ('Lap time duration.', 'Lap Data', 'time', 'high')
        elif 'number' in col_lower or 'num' in col_lower:
            return ('Lap number identifier.', 'Lap Data', None, 'medium')
        elif 'dist' in col_lower or 'distance' in col_lower:
            return ('Distance from start/finish line.', 'Lap Data', 'meters', 'high')
        elif 'improvement' in col_lower:
            return ('Lap time improvement indicator.', 'Lap Data', None, 'medium')
        else:
            return ('Lap-related data field.', 'Lap Data', None, 'medium')
    
    # Position/Ranking fields
    if col_lower in ['pos', 'position', 'rank', 'ranking']:
        return ('Final race position/ranking.', 'Results', None, 'high')
    elif col_lower == 'pic':
        return ('Position in class.', 'Results', None, 'high')
    elif col_lower == 'class_type' or col_lower == 'class':
        return ('Racing class/category (e.g., Am for Amateur).', 'Results', None, 'high')
    
    # Time/Gap fields
    if col_lower.startswith('gap_'):
        if 'first' in col_lower:
            return ('Time gap to first place.', 'Timing', 'time', 'high')
        elif 'previous' in col_lower or 'prev' in col_lower:
            return ('Time gap to previous position.', 'Timing', 'time', 'high')
        else:
            return ('Time gap measurement.', 'Timing', 'time', 'medium')
    
    if col_lower in ['elapsed', 'elapsed_time', 'total_time']:
        return ('Total elapsed time from race start.', 'Timing', 'time', 'high')
    
    # Sector fields
    if re.match(r'^s[123]$', col_lower):
        sector_num = col_lower[1]
        return (f'Sector {sector_num} time.', 'Sector Analysis', 'time', 'high')
    elif re.match(r'^s[123]_', col_lower):
        if 'improvement' in col_lower:
            sector_num = col_lower[1]
            return (f'Sector {sector_num} time improvement indicator.', 'Sector Analysis', None, 'high')
        elif 'seconds' in col_lower:
            sector_num = col_lower[1]
            return (f'Sector {sector_num} time in seconds.', 'Sector Analysis', 'seconds', 'high')
        elif 'large' in col_lower:
            sector_num = col_lower[1]
            return (f'Sector {sector_num} time in large format.', 'Sector Analysis', 'time', 'medium')
        else:
            sector_num = col_lower[1]
            return (f'Sector {sector_num} related data.', 'Sector Analysis', None, 'medium')
    
    # Sector intermediate points (IM1a, IM2a, etc.)
    if re.match(r'^(IM[123]a?|FL)', col_name, re.IGNORECASE):
        sector_map = SECTOR_MAPPING.get(col_name, 'Unknown sector')
        return (f'Intermediate timing point {col_name} (maps to {sector_map}).', 'Sector Analysis', 'time', 'high')
    elif re.match(r'^INT-[12]', col_name, re.IGNORECASE):
        return (f'Intermediate timing point between sectors ({col_name}).', 'Sector Analysis', 'time', 'medium')
    
    # Weather fields
    if 'temp' in col_lower:
        if 'air' in col_lower:
            return ('Air temperature reading.', 'Weather', 'Celsius', 'high')
        elif 'track' in col_lower:
            return ('Track surface temperature.', 'Weather', 'Celsius', 'high')
        else:
            return ('Temperature measurement.', 'Weather', 'Celsius', 'medium')
    elif col_lower == 'humidity':
        return ('Relative humidity percentage.', 'Weather', '%', 'high')
    elif col_lower == 'pressure':
        return ('Atmospheric pressure.', 'Weather', 'hPa', 'high')
    elif 'wind' in col_lower:
        if 'speed' in col_lower:
            return ('Wind speed.', 'Weather', 'm/s or km/h', 'high')
        elif 'direction' in col_lower:
            return ('Wind direction in degrees.', 'Weather', 'degrees', 'high')
        else:
            return ('Wind-related measurement.', 'Weather', None, 'medium')
    elif col_lower == 'rain':
        return ('Rain indicator (0=no rain, 1=rain).', 'Weather', 'boolean', 'high')
    
    # Speed fields
    if 'speed' in col_lower:
        if 'top' in col_lower:
            return ('Top speed achieved.', 'Telemetry', 'km/h', 'high')
        else:
            return ('Vehicle speed measurement.', 'Telemetry', 'km/h', 'medium')
    elif col_lower == 'kph':
        return ('Speed in kilometers per hour.', 'Telemetry', 'km/h', 'high')
    
    # Driver fields
    if col_lower == 'driver' or col_lower.startswith('driver_'):
        if 'number' in col_lower:
            return ('Driver number identifier.', 'Identification', None, 'medium')
        else:
            return ('Driver-related identifier.', 'Identification', None, 'low')
    
    # Number/ID fields
    if col_lower == 'number' or col_lower.endswith('_number'):
        return ('Numeric identifier (context-dependent: may be car number, driver number, etc.).', 'Identification', None, 'low')
    elif col_lower.endswith('_num') or col_lower.endswith('_id'):
        return ('Identifier field (ID or number).', 'Identification', None, 'low')
    
    # Time format fields
    if 'time' in col_lower or col_lower.endswith('_time'):
        if 'best' in col_lower or 'bestlap' in col_lower:
            return ('Best lap time for the specified lap.', 'Lap Data', 'time', 'high')
        elif 'hour' in col_lower:
            return ('Time of day in HH:MM:SS format.', 'Timing', None, 'high')
        elif re.match(r'.*_\d+_time$', col_lower):
            return ('Timing point timestamp.', 'Timing', None, 'medium')
        else:
            return ('Time measurement or timestamp.', 'Timing', None, 'medium')
    
    # Elapsed time fields
    if 'elapsed' in col_lower:
        return ('Elapsed time from a reference point.', 'Timing', 'time', 'medium')
    
    # Telemetry-specific fields
    if 'telemetry' in col_lower:
        if 'name' in col_lower:
            return ('Telemetry parameter name (e.g., Speed, Gear, nmot, ath, etc.). Maps to known telemetry parameters.', 'Telemetry', None, 'high')
        elif 'value' in col_lower:
            return ('Telemetry parameter value corresponding to the telemetry_name. Unit depends on the parameter (see telemetry_parameters list).', 'Telemetry', None, 'high')
        else:
            return ('Telemetry-related data field.', 'Telemetry', None, 'medium')
    
    # Value fields
    if col_lower == 'value':
        # Context-dependent: could be timestamp, telemetry value, etc.
        if 'time' in file_name.lower():
            return ('Timestamp value for the event.', 'Timing', None, 'medium')
        elif 'telemetry' in file_name.lower():
            return ('Telemetry parameter value. Unit depends on the telemetry parameter type.', 'Telemetry', None, 'high')
        else:
            return ('Measured value (context-dependent).', 'Telemetry', None, 'low')
    
    # Improvement indicators
    if 'improvement' in col_lower:
        return ('Improvement indicator (likely boolean or flag).', 'Lap Data', None, 'medium')
    
    # Pit-related
    if 'pit' in col_lower:
        if 'time' in col_lower:
            return ('Pit stop time duration.', 'Pit Strategy', 'time', 'high')
        elif 'crossing' in col_lower or 'finish' in col_lower:
            return ('Flag indicating if vehicle crossed finish line while in pit.', 'Pit Strategy', 'boolean', 'high')
        else:
            return ('Pit-related data field.', 'Pit Strategy', None, 'medium')
    
    # Flag fields
    if 'flag' in col_lower:
        return ('Status flag or indicator (context-dependent).', 'Status', None, 'medium')
    
    # Manufacturer/Vehicle info
    if col_lower == 'vehicle' or col_lower == 'manufacturer':
        return ('Vehicle or manufacturer name.', 'Identification', None, 'medium')
    
    # Group/Class fields
    if col_lower == 'group':
        return ('Racing group classification.', 'Results', None, 'medium')
    
    # Expire/TTL fields
    if 'expire' in col_lower:
        return ('Expiration timestamp (may be unused).', 'Metadata', None, 'low')
    
    # Outing fields
    if col_lower == 'outing':
        return ('Outing/session number identifier.', 'Metadata', None, 'medium')
    
    # Laps field
    if col_lower == 'laps' or col_lower == 'total_driver_laps':
        return ('Total number of laps completed by driver/vehicle.', 'Lap Data', None, 'high')
    
    # Average fields
    if col_lower == 'average' or 'avg' in col_lower:
        return ('Average value calculation.', 'Statistics', None, 'medium')
    
    # UTC time fields
    if 'utc' in col_lower:
        if 'seconds' in col_lower:
            return ('UTC timestamp in seconds since epoch.', 'Timing', 'seconds', 'high')
        elif 'str' in col_lower:
            return ('UTC timestamp as string.', 'Timing', None, 'high')
        else:
            return ('UTC timestamp.', 'Timing', None, 'high')
    
    # Best lap fields
    if re.match(r'bestlap_\d+', col_lower):
        lap_num = re.search(r'\d+', col_lower).group()
        return (f'Best lap time #{lap_num} for the driver.', 'Lap Data', 'time', 'high')
    elif re.match(r'bestlap_\d+_lapnum', col_lower):
        lap_num = re.search(r'\d+', col_lower).group()
        return (f'Lap number where best lap #{lap_num} occurred.', 'Lap Data', None, 'high')
    
    # Pattern-based inference for numeric types
    if dtype.startswith('int') or dtype.startswith('float'):
        if any(v and isinstance(v, (int, float)) and (v > 10000 or v < -10000) for v in sample_values if v is not None):
            if 'time' in col_lower:
                return ('Time value in milliseconds or large time format.', 'Timing', 'ms or time', 'medium')
        elif any(v and isinstance(v, (int, float)) and 0 <= v <= 100 for v in sample_values if v is not None):
            if '%' not in col_lower and 'percent' not in col_lower:
                return ('Numeric value (likely percentage, ratio, or small measurement).', 'Measurement', None, 'low')
    
    # Pattern-based inference for string types
    if dtype == 'object' and sample_values:
        first_val = sample_values[0]
        if isinstance(first_val, str):
            # ISO timestamp pattern
            if re.match(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}', first_val):
                return ('ISO 8601 formatted timestamp.', 'Timing', None, 'high')
            # Time format MM:SS.mmm
            elif re.match(r'\d{1,2}:\d{2}\.\d{3}', first_val):
                return ('Time in MM:SS.mmm format.', 'Timing', 'time', 'high')
            # Time format HH:MM:SS
            elif re.match(r'\d{1,2}:\d{2}:\d{2}', first_val):
                return ('Time in HH:MM:SS format.', 'Timing', None, 'high')
            # Vehicle ID pattern
            elif re.match(r'GR86-', first_val):
                return ('Vehicle identifier in GR86 format.', 'Identification', None, 'high')
    
    # Default fallback
    return (f'Column named "{col_name}" - description to be determined from context.', 'Unknown', None, 'low')


def infer_file_purpose(file_name: str) -> Tuple[str, str]:
    """
    Infers file purpose and category from filename.
    
    Returns:
        (purpose_description, category)
    """
    fname_lower = file_name.lower()
    
    if 'telemetry' in fname_lower:
        return ('Raw vehicle telemetry data in long format (one row per parameter per timestamp).', 'Telemetry')
    elif 'lap_time' in fname_lower:
        return ('Lap time records for vehicles.', 'Lap Data')
    elif 'lap_start' in fname_lower:
        return ('Lap start timestamp records for vehicles.', 'Lap Data')
    elif 'lap_end' in fname_lower:
        return ('Lap end timestamp records for vehicles.', 'Lap Data')
    elif 'results' in fname_lower:
        if 'class' in fname_lower:
            return ('Race results grouped by racing class/category.', 'Results')
        else:
            return ('Overall race results with positions and timing.', 'Results')
    elif 'analysis' in fname_lower and 'section' in fname_lower:
        return ('Detailed lap analysis with sector/section breakdowns and intermediate timing points.', 'Sector Analysis')
    elif 'best' in fname_lower and 'lap' in fname_lower:
        return ('Best lap times per driver (top 10 laps with lap numbers and averages).', 'Lap Data')
    elif 'weather' in fname_lower:
        return ('Weather conditions during the race (temperature, humidity, wind, pressure, rain).', 'Weather')
    else:
        return ('Data file - purpose inferred from filename patterns.', 'General')


def analyze_sample_values(sample_values: List[Any], dtype: str) -> Dict[str, Any]:
    """
    Analyzes sample values to extract additional context.
    
    Returns:
        Dictionary with analysis results (ranges, patterns, etc.)
    """
    analysis = {
        'min_value': None,
        'max_value': None,
        'has_nulls': False,
        'pattern': None
    }
    
    if not sample_values:
        return analysis
    
    numeric_values = [v for v in sample_values if v is not None and isinstance(v, (int, float))]
    
    if numeric_values:
        analysis['min_value'] = min(numeric_values)
        analysis['max_value'] = max(numeric_values)
    
    if dtype == 'object' and sample_values:
        first_val = sample_values[0]
        if isinstance(first_val, str):
            if re.match(r'\d{4}-\d{2}-\d{2}T', first_val):
                analysis['pattern'] = 'ISO8601_timestamp'
            elif re.match(r'\d{1,2}:\d{2}', first_val):
                analysis['pattern'] = 'time_format'
            elif re.match(r'GR86-', first_val):
                analysis['pattern'] = 'vehicle_id_format'
    
    return analysis


def get_column_category(col_name: str, file_name: str) -> str:
    """
    Determines the category for a column based on name and context.
    """
    desc, cat, _, _ = infer_column_description(col_name, 'object', [], file_name)
    return cat

