"""
Generate comprehensive semantic layer documentation for Sonoma Race 1 data.
Outputs both JSON and Markdown formats with inferred descriptions and confidence levels.
"""

import os
import json
import pandas as pd
from typing import Dict, List, Any
from pathlib import Path
from semantic_inference import (
    infer_column_description,
    infer_file_purpose,
    analyze_sample_values,
    KNOWN_TELEMETRY_PARAMS,
    SECTOR_MAPPING
)


# Data directory relative to this script
SCRIPT_DIR = Path(__file__).parent
DATA_DIR = SCRIPT_DIR.parent.parent / 'data' / 'Sonoma' / 'Race 1'

# Known issues from documentation
KNOWN_ISSUES = [
    {
        'field': 'timestamp',
        'issue': 'ECU time may not be accurate; use meta_time for reliable message ordering.',
        'severity': 'high'
    },
    {
        'field': 'lap',
        'issue': 'Lap count can be lost or erroneously reported (e.g., 32768); rely on time values and lap distance for accurate lap determination.',
        'severity': 'high'
    },
    {
        'field': 'vehicle_id',
        'issue': 'Identify vehicles using the unique chassis number (e.g., \'004\' in GR86-004-78), as the car number (\'78\') may change.',
        'severity': 'medium'
    }
]


def extract_schema_from_file(file_path: Path) -> Dict[str, Any]:
    """
    Extracts schema and metadata from a CSV file.
    """
    file_name = file_path.name
    
    # Try reading CSV with possible ";" or "," delimiter
    try:
        df = pd.read_csv(file_path)
        if df.shape[1] == 1:
            # Try semicolon delimiter
            df = pd.read_csv(file_path, delimiter=';')
    except Exception as e:
        print(f'Error loading {file_name}: {e}')
        return None
    
    # Get file purpose
    purpose, category = infer_file_purpose(file_name)
    
    # Get schema info for each column
    columns_info = []
    for col in df.columns:
        # Get basic stats
        sample_vals = df[col].dropna().unique()[:10].tolist()
        dtype = str(df[col].dtype)
        n_unique = df[col].nunique()
        n_null = df[col].isnull().sum()
        n_total = len(df)
        
        # Infer description, category, unit, confidence
        description, col_category, unit, confidence = infer_column_description(
            col, dtype, sample_vals, file_name
        )
        
        # Analyze sample values
        value_analysis = analyze_sample_values(sample_vals, dtype)
        # Convert numpy types in value_analysis
        if value_analysis.get('min_value') is not None:
            value_analysis['min_value'] = float(value_analysis['min_value'])
        if value_analysis.get('max_value') is not None:
            value_analysis['max_value'] = float(value_analysis['max_value'])
        
        # Get numeric statistics if applicable
        stats = {}
        if dtype.startswith('int') or dtype.startswith('float'):
            if not df[col].isnull().all():
                min_val = df[col].min()
                max_val = df[col].max()
                mean_val = df[col].mean()
                stats['min'] = float(min_val) if pd.notna(min_val) else None
                stats['max'] = float(max_val) if pd.notna(max_val) else None
                stats['mean'] = float(mean_val) if pd.notna(mean_val) else None
        
        # Check for known issues
        issues = []
        for known_issue in KNOWN_ISSUES:
            issue_field = known_issue['field'].lower()
            col_lower = col.lower()
            # More precise matching
            if issue_field == 'timestamp':
                # Only match exact timestamp field or if it's clearly a timestamp
                if col_lower == 'timestamp' or (col_lower.endswith('_timestamp') and 'lap' not in col_lower):
                    issues.append({
                        'severity': known_issue['severity'],
                        'message': known_issue['issue']
                    })
            elif issue_field == 'lap':
                # Only match lap count/number fields, not lap time or elapsed fields
                if (col_lower == 'lap' or col_lower.endswith('_lapnum') or 
                    (col_lower.endswith('_lap') and 'time' not in col_lower and 'elapsed' not in col_lower and 'num' not in col_lower and col_lower != 'elapsed')):
                    issues.append({
                        'severity': known_issue['severity'],
                        'message': known_issue['issue']
                    })
            elif issue_field == 'vehicle_id':
                # Match vehicle_id or vehicle-related ID fields
                if 'vehicle' in col_lower and ('id' in col_lower or col_lower == 'vehicle'):
                    issues.append({
                        'severity': known_issue['severity'],
                        'message': known_issue['issue']
                    })
        
        col_info = {
            'name': col,
            'data_type': dtype,
            'description': description,
            'category': col_category,
            'unit': unit,
            'confidence': confidence,
            'statistics': {
                'n_unique': int(n_unique),
                'n_null': int(n_null),
                'n_total': int(n_total),
                'null_percentage': round((n_null / n_total) * 100, 2) if n_total > 0 else 0.0,
                **stats
            },
            'sample_values': [str(v) if v is not None else None for v in sample_vals[:5]],
            'value_analysis': value_analysis,
            'issues': issues if issues else None
        }
        
        columns_info.append(col_info)
    
    return {
        'file_name': file_name,
        'file_path': str(file_path.relative_to(DATA_DIR.parent.parent)),
        'purpose': purpose,
        'category': category,
        'metadata': {
            'n_rows': int(df.shape[0]),
            'n_cols': int(df.shape[1]),
            'delimiter': ';' if ';' in open(file_path, 'r').readline() else ','
        },
        'columns': columns_info
    }


def convert_to_json_serializable(obj):
    """Convert pandas/numpy types to JSON-serializable types."""
    import numpy as np
    
    if isinstance(obj, (pd.Timestamp, pd.Timedelta)):
        return str(obj)
    elif isinstance(obj, dict):
        return {k: convert_to_json_serializable(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [convert_to_json_serializable(item) for item in obj]
    elif pd.isna(obj):
        return None
    elif isinstance(obj, (np.integer, np.int64, np.int32, np.int16, np.int8)):
        return int(obj)
    elif isinstance(obj, (np.floating, np.float64, np.float32)):
        return float(obj)
    elif hasattr(obj, 'item'):  # numpy scalar
        return obj.item()
    elif isinstance(obj, type) and 'numpy' in str(type(obj)):
        return str(obj)
    return obj


def generate_json_output(all_schemas: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Generates structured JSON output.
    """
    output = {
        'dataset': {
            'name': 'TGRNA GR CUP NORTH AMERICA Racing Data',
            'series': 'TGRNA GR CUP NORTH AMERICA (SRO)',
            'track': 'Sonoma Raceway',
            'race': 'Race 1',
            'version': '1.0',
            'generated_at': pd.Timestamp.now().isoformat()
        },
        'telemetry_parameters': [
            {
                'name': name,
                **params
            }
            for name, params in KNOWN_TELEMETRY_PARAMS.items()
        ],
        'track_sector_mapping': SECTOR_MAPPING,
        'known_issues': KNOWN_ISSUES,
        'files': all_schemas,
        'file_categories': {
            'Telemetry': [f['file_name'] for f in all_schemas if f['category'] == 'Telemetry'],
            'Lap Data': [f['file_name'] for f in all_schemas if f['category'] == 'Lap Data'],
            'Results': [f['file_name'] for f in all_schemas if f['category'] == 'Results'],
            'Sector Analysis': [f['file_name'] for f in all_schemas if f['category'] == 'Sector Analysis'],
            'Weather': [f['file_name'] for f in all_schemas if f['category'] == 'Weather'],
            'General': [f['file_name'] for f in all_schemas if f['category'] == 'General']
        },
        'relationships': {
            'vehicle_id_links': [
                'All telemetry and lap files use vehicle_id to link records',
                'Results files use NUMBER or vehicle_id to identify vehicles'
            ],
            'lap_number_links': [
                'Lap time files link to sector analysis files via lap numbers',
                'Best lap files aggregate data from lap time files'
            ],
            'timestamp_links': [
                'meta_time can be used to synchronize data across telemetry files',
                'Weather data can be linked via timestamp to race events'
            ]
        }
    }
    
    return output


def generate_markdown_output(all_schemas: List[Dict[str, Any]], json_data: Dict[str, Any]) -> str:
    """
    Generates human-readable Markdown output.
    """
    md_lines = [
        '# Semantic Layer Documentation: Sonoma Race 1 Data',
        '',
        '> **Generated:** ' + json_data['dataset']['generated_at'],
        '> **Track:** ' + json_data['dataset']['track'],
        '> **Race:** ' + json_data['dataset']['race'],
        '',
        'This document provides comprehensive semantic descriptions for all attributes in the Sonoma Race 1 dataset. Descriptions are inferred with confidence levels to help AI systems and analysts understand the data structure.',
        '',
        '## Table of Contents',
        '',
        '1. [Dataset Overview](#dataset-overview)',
        '2. [Telemetry Parameters](#telemetry-parameters)',
        '3. [File Descriptions](#file-descriptions)',
        '4. [Column Details](#column-details)',
        '5. [Known Issues & Warnings](#known-issues--warnings)',
        '6. [Data Relationships](#data-relationships)',
        '',
        '---',
        '',
        '## Dataset Overview',
        '',
        f"- **Series:** {json_data['dataset']['series']}",
        f"- **Track:** {json_data['dataset']['track']}",
        f"- **Race:** {json_data['dataset']['race']}",
        f"- **Total Files:** {len(all_schemas)}",
        '',
        '### File Categories',
        '',
    ]
    
    # File categories
    for category, files in json_data['file_categories'].items():
        if files:
            md_lines.append(f"**{category}:** {len(files)} file(s)")
            for fname in files:
                md_lines.append(f"  - `{fname}`")
            md_lines.append('')
    
    md_lines.extend([
        '---',
        '',
        '## Telemetry Parameters',
        '',
        'Known telemetry parameters available in the telemetry data files:',
        '',
        '| Parameter | Category | Unit | Description |',
        '|-----------|----------|------|-------------|'
    ])
    
    for param in json_data['telemetry_parameters']:
        md_lines.append(
            f"| `{param['name']}` | {param['category']} | {param['unit'] or 'N/A'} | {param['description']} |"
        )
    
    md_lines.extend([
        '',
        '---',
        '',
        '## File Descriptions',
        ''
    ])
    
    # File-by-file breakdown
    for schema in all_schemas:
        md_lines.extend([
            f"### `{schema['file_name']}`",
            '',
            f"**Purpose:** {schema['purpose']}",
            '',
            f"**Category:** {schema['category']}",
            '',
            f"**Metadata:**",
            f"- Rows: {schema['metadata']['n_rows']:,}",
            f"- Columns: {schema['metadata']['n_cols']}",
            f"- Delimiter: {schema['metadata']['delimiter']}",
            '',
            f"**Columns:** {len(schema['columns'])}",
            '',
        ])
    
    md_lines.extend([
        '---',
        '',
        '## Column Details',
        ''
    ])
    
    # Detailed column information by file
    for schema in all_schemas:
        md_lines.extend([
            f"### `{schema['file_name']}`",
            '',
            '| Column | Type | Category | Unit | Description | Confidence |',
            '|--------|------|----------|------|-------------|------------|'
        ])
        
        for col in schema['columns']:
            confidence_badge = {
                'high': '🟢 High',
                'medium': '🟡 Medium',
                'low': '🔴 Low'
            }.get(col['confidence'], col['confidence'].title())
            
            unit_str = col['unit'] or 'N/A'
            desc = col['description'].replace('|', '\\|')  # Escape pipes in description
            
            md_lines.append(
                f"| `{col['name']}` | {col['data_type']} | {col['category']} | {unit_str} | {desc} | {confidence_badge} |"
            )
        
        md_lines.append('')
        
        # Add statistics and sample values for each column
        md_lines.append('<details>')
        md_lines.append(f"<summary>Detailed Statistics: {schema['file_name']}</summary>")
        md_lines.append('')
        
        for col in schema['columns']:
            md_lines.extend([
                f"#### `{col['name']}`",
                '',
                f"- **Unique Values:** {col['statistics']['n_unique']:,}",
                f"- **Null Values:** {col['statistics']['n_null']:,} ({col['statistics']['null_percentage']}%)",
            ])
            
            if 'min' in col['statistics'] and col['statistics']['min'] is not None:
                md_lines.append(f"- **Range:** {col['statistics']['min']} to {col['statistics']['max']}")
                if 'mean' in col['statistics'] and col['statistics']['mean'] is not None:
                    md_lines.append(f"- **Mean:** {col['statistics']['mean']:.2f}")
            
            if col['sample_values']:
                sample_str = ', '.join([f"`{v}`" for v in col['sample_values'][:5] if v is not None])
                md_lines.append(f"- **Sample Values:** {sample_str}")
            
            if col['issues']:
                md_lines.append('')
                md_lines.append('⚠️ **Known Issues:**')
                for issue in col['issues']:
                    md_lines.append(f"  - [{issue['severity'].upper()}] {issue['message']}")
            
            md_lines.append('')
        
        md_lines.append('</details>')
        md_lines.append('')
    
    md_lines.extend([
        '---',
        '',
        '## Known Issues & Warnings',
        ''
    ])
    
    for issue in json_data['known_issues']:
        severity_emoji = {'high': '🔴', 'medium': '🟡', 'low': '🟢'}.get(issue.get('severity', 'medium'), '⚠️')
        md_lines.append(f"### {severity_emoji} `{issue['field']}`")
        md_lines.append('')
        md_lines.append(issue['issue'])
        md_lines.append('')
    
    md_lines.extend([
        '---',
        '',
        '## Data Relationships',
        '',
        '### Linking Fields',
        ''
    ])
    
    for rel_type, descriptions in json_data['relationships'].items():
        md_lines.append(f"**{rel_type.replace('_', ' ').title()}:**")
        for desc in descriptions:
            md_lines.append(f"  - {desc}")
        md_lines.append('')
    
    md_lines.extend([
        '### Sector Mapping',
        '',
        'Intermediate timing points map to track sectors as follows:',
        '',
        '| Timing Point | Sector |',
        '|---------------|--------|'
    ])
    
    for im_point, sector in json_data['track_sector_mapping'].items():
        md_lines.append(f"| `{im_point}` | {sector} |")
    
    md_lines.extend([
        '',
        '---',
        '',
        '## Usage Notes',
        '',
        '### Confidence Levels',
        '',
        '- **🟢 High Confidence:** Description based on clear patterns, known documentation, or obvious naming conventions',
        '- **🟡 Medium Confidence:** Description inferred from reasonable patterns and data analysis',
        '- **🔴 Low Confidence:** Generic description based primarily on column name; may need manual verification',
        '',
        '### Recommendations',
        '',
        '1. Use `meta_time` instead of `timestamp` for reliable chronological ordering',
        '2. Use chassis number (middle part of `vehicle_id`) for unique vehicle identification',
        '3. Validate lap numbers and filter out anomalous values (e.g., 32768)',
        '4. Cross-reference telemetry parameters with known parameter list above',
        '5. Use sector mapping to understand intermediate timing point locations',
        ''
    ])
    
    return '\n'.join(md_lines)


def main():
    """
    Main function to generate semantic layer documentation.
    """
    print(f"Scanning data directory: {DATA_DIR}")
    
    if not DATA_DIR.exists():
        print(f"Error: Data directory not found: {DATA_DIR}")
        return
    
    # Get all CSV files
    csv_files = sorted([f for f in DATA_DIR.iterdir() if f.suffix.lower() == '.csv'])
    
    if not csv_files:
        print(f"No CSV files found in {DATA_DIR}")
        return
    
    print(f"Found {len(csv_files)} CSV files")
    
    # Extract schemas from all files
    all_schemas = []
    for csv_file in csv_files:
        print(f"Processing: {csv_file.name}")
        schema = extract_schema_from_file(csv_file)
        if schema:
            all_schemas.append(schema)
    
    print(f"\nProcessed {len(all_schemas)} files")
    
    # Generate JSON output
    json_output = generate_json_output(all_schemas)
    json_output = convert_to_json_serializable(json_output)
    json_path = SCRIPT_DIR / 'semantic_layer.json'
    
    print(f"\nWriting JSON output to: {json_path}")
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(json_output, f, indent=2, ensure_ascii=False)
    
    # Generate Markdown output
    md_output = generate_markdown_output(all_schemas, json_output)
    md_path = SCRIPT_DIR / 'semantic_layer.md'
    
    print(f"Writing Markdown output to: {md_path}")
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write(md_output)
    
    print("\n✅ Semantic layer generation complete!")
    print(f"  - JSON: {json_path}")
    print(f"  - Markdown: {md_path}")


if __name__ == '__main__':
    main()

