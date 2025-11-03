# 🏁 TGRNA GR Cup Hackathon Project

## Project Structure

This repository contains work for the GR Cup Hackathon with separate branches for each category:

### Branches

- **`main`** - Main branch with shared resources (EDA, docs)
- **`driver-training-insights`** - Driver Training & Insights category
- **`pre-event-prediction`** - Pre-Event Prediction category  
- **`post-event-analysis`** - Post-Event Analysis category
- **`real-time-analytics`** - Real-Time Analytics category (recommended)

## Setup with UV

This project uses [uv](https://github.com/astral-sh/uv) for fast Python package management.

### Quick Start

```bash
# Create virtual environment
uv venv

# Activate virtual environment
source .venv/bin/activate  # On macOS/Linux
# or
.venv\Scripts\activate  # On Windows

# Install dependencies
uv pip install -r requirements.txt

# Or use uv sync (if using pyproject.toml)
uv sync
```

### Running Code

```bash
# Activate environment first
source .venv/bin/activate

# Run EDA script
python eda_exploration.py

# Start Jupyter
jupyter notebook

# Or with uv run
uv run jupyter notebook
```

## Data Structure

- `data/Sonoma/` - Race data for Sonoma Raceway
  - `Race 1/` - Race 1 data files
  - `Race 2/` - Race 2 data files
- `docs/` - Documentation and approach notes
- `notebooks/` - Jupyter notebooks for analysis
- `eda_exploration.py` - Exploratory data analysis script

## Categories

See `docs/hack_requirements.md` for full category descriptions.
