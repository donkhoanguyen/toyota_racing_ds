# Git Branch Structure

## Available Branches

- **`main`** - Main branch with shared resources
  - EDA script (`eda_exploration.py`)
  - Documentation (`docs/`)
  - README

- **`driver-training-insights`** - Category 1: Driver Training & Insights
- **`pre-event-prediction`** - Category 2: Pre-Event Prediction
- **`post-event-analysis`** - Category 3: Post-Event Analysis
- **`real-time-analytics`** - Category 4: Real-Time Analytics (recommended)

## Usage

```bash
# Switch to a category branch
git checkout real-time-analytics

# Work on that category
# ... make changes ...

# Commit your work
git add .
git commit -m "Add pit strategy calculator"

# Switch to another category
git checkout driver-training-insights

# Compare branches
git diff main..real-time-analytics
```

## Strategy

You can now:
1. Work on different categories in parallel
2. Keep each category's code separate
3. Easily switch between approaches
4. Merge the best solution back to main when ready

