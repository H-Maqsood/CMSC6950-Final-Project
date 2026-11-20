
# CMSC6950 Final Project

## Statistical Analysis of Earthquake Activity in Western Canada (2020–2025)

This project analyzes earthquake activity in coastal Western Canada from 2020 to 2025 using Python.

The analysis focuses on earthquake magnitudes, frequency, depth, extreme events, and changes over time.

## Data Source

The earthquake records were obtained from the Canadian National Earthquake Database, maintained by Natural Resources Canada.

Website:
https://www.earthquakescanada.nrcan.gc.ca/stndon/NEDB-BNDS/bulletin-en.php

The original dataset contains 5,792 earthquake records with magnitudes of 2.5 or greater.

For this project, a coastal Western Canada study region was selected using the following geographic boundaries:

- Latitude: 49.5 to 56 degrees North
- Longitude: -132 to -122 degrees

Duplicate event IDs were removed, and one identified Alaska-related event was excluded.

The resulting dataset contains 1,957 earthquake records.

The geographic boundaries represent a coastal study region, including nearby offshore areas, rather than the exact political boundaries of Canada.

## Project Structure

- `data/` - Original and cleaned earthquake datasets
- `src/` - Python scripts for data processing and visualization
- `tests/` - Unit tests for mathematical and statistical functions
- `figures/` - Generated plots
- `requirements.txt` - Required Python libraries

## Requirements

The project uses Python 3 with the following libraries:

- pandas
- matplotlib
- pytest

Install the dependencies by running:

```bash
python -m pip install -r requirements.txt
```

## Running the Project

Run all commands from the main project directory.

### 1. Inspect the original dataset

```bash
python src/inspect_data.py
```

This displays the number of records, column names, missing values, duplicate IDs, magnitude information, and date range.

### 2. Clean the earthquake data

```bash
python src/clean_data.py
```

This script removes duplicate event IDs, applies the selected geographic filter, excludes the identified Alaska-related event, and sorts the records chronologically.

The cleaned dataset is saved as:

`data/western_canada_earthquakes_clean.csv`

### 3. Generate Figure 1

```bash
python src/plot_magnitudes.py
```

This produces a scatter plot showing earthquake magnitude against the date of occurrence.

The figure is saved as:

`figures/earthquake_magnitudes.png`

## Planned Analysis

The project will include:

- Monthly and yearly earthquake frequency
- Earthquake magnitude distributions
- Extreme earthquake statistics
- Sensitivity analysis using different magnitude thresholds
- Estimated earthquake energy using E = 10^(1.5M + 4.8)
- Statistical trends and relationships between measurements

Python functions will be developed and tested using pytest.

## Project Status

Initial data inspection, cleaning, and the first visualization are complete.

Additional statistical analysis, unit tests, and figures will be added as the project progresses.
