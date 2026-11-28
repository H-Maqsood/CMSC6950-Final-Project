
# CMSC6950 Final Project

## Statistical Analysis of Earthquake Activity in Western Canada (2020–2025)

This project analyzes earthquake activity in coastal Western Canada from 2020 to 2025 using Python.

The analysis focuses on earthquake magnitudes, frequency, depth, extreme events, estimated seismic energy, and statistical trends over time.

## Data Source

The earthquake records were obtained from the Canadian National Earthquake Database, maintained by Natural Resources Canada.

Website:
https://www.earthquakescanada.nrcan.gc.ca/stndon/NEDB-BNDS/bulletin-en.php

The original dataset contains 5,792 earthquake records with magnitudes of 2.5 or greater.

For this project, a coastal Western Canada study region was selected using the following geographic boundaries:

- Latitude: 49.5 to 56 degrees North
- Longitude: -132 to -122 degrees

Duplicate event IDs were removed, and one identified Alaska-related event was excluded.

The resulting dataset contains 1,957 earthquake records covering 2020–2025.

These geographic boundaries represent a coastal study region, including nearby offshore areas, rather than the exact political boundaries of Canada.

## Project Structure

- `data/` - Original and cleaned earthquake datasets
- `src/` - Python scripts for data processing, statistical analysis, and visualization
- `tests/` - Unit tests for mathematical and statistical functions
- `figures/` - Generated plots
- `requirements.txt` - Required Python libraries

## Requirements

The project uses Python 3 with the following libraries:

- pandas
- matplotlib
- numpy
- scipy
- pytest

Install the dependencies from the main project directory:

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

### 3. Generate the Figures

All six figures can be reproduced independently using Python scripts.

**Figure 1: Earthquake Magnitude Over Time**

```bash
python src/plot_magnitudes.py
```

Output: `figures/earthquake_magnitudes.png`

**Figure 2: Estimated Earthquake Energy Over Time**

```bash
python src/plot_earthquake_energy.py
```

Output: `figures/earthquake_energy.png`

Energy is estimated using:

E = 10^(1.5M + 4.8)

where M is earthquake magnitude and E is estimated seismic energy in joules.

**Figure 3: Extreme Earthquake Threshold Analysis**

```bash
python src/plot_extreme_events.py
```

Output: `figures/extreme_earthquakes.png`

This figure compares earthquake counts and percentages for magnitude thresholds of 3.0, 3.5, 4.0, 4.5, and 5.0.

**Figure 4: Monthly Earthquake Frequency and Moving Average**

```bash
python src/plot_monthly_frequency.py
```

Output: `figures/monthly_earthquake_frequency.png`

This figure shows monthly earthquake counts, a six-month moving average, and the highest-activity month.

**Figure 5: Earthquake Magnitude Distribution**

```bash
python src/plot_magnitude_distribution.py
```

Output: `figures/magnitude_distribution.png`

This figure displays a histogram of earthquake magnitudes, with mean and median reference lines.

**Figure 6: Earthquake Magnitude vs. Depth**

```bash
python src/plot_magnitude_depth.py
```

Output: `figures/magnitude_vs_depth.png`

This figure examines the relationship between earthquake magnitude and depth using a scatter plot and Pearson's correlation coefficient.

## Statistical Analysis

The project includes the following analyses:

### Earthquake Energy

The `earthquake_energy.py` module estimates seismic energy from earthquake magnitude.

### Extreme Earthquake Statistics

The `extreme_analysis.py` module calculates the number and percentage of earthquakes exceeding selected magnitude thresholds.

### Monthly Earthquake Frequency

The `monthly_analysis.py` module calculates monthly earthquake counts and moving averages.

### Magnitude-Depth Correlation

Run:

```bash
python src/depth_analysis.py
```

Pearson correlation for the cleaned dataset:

- Number of earthquakes: 1,957
- Mean depth: 10.23 km
- Correlation coefficient: -0.0079

This indicates almost no linear relationship between earthquake magnitude and depth in the selected dataset.

### Statistical Trend Analysis

Run:

```bash
python src/trend_analysis.py
```

Linear regression was applied to 72 monthly earthquake counts.

Results:

- Regression slope: 0.2650 earthquakes per month per month
- P-value: 0.101936
- R-squared: 0.0378

The overall linear trend was not statistically significant at the 5% level under the ordinary linear regression model.

A sensitivity analysis excluding September 2023, the highest-activity month with 229 earthquakes, produced:

- Slope: 0.2095
- P-value: 0.015213

This demonstrates that the inferred trend is sensitive to unusually active months. Because earthquake counts may be clustered and autocorrelated, regression significance should be interpreted cautiously.

## Unit Tests

Mathematical and statistical functions are tested using pytest.

Run the complete test suite:

```bash
python -m pytest tests/ -v
```

The project currently contains 25 passing unit tests covering:

- Earthquake energy estimation
- Extreme earthquake statistics
- Monthly earthquake frequency and moving averages
- Linear trend analysis
- Magnitude-depth correlation

## Main Findings

The analysis of 1,957 recorded earthquakes in the selected coastal Western Canada study region found that:

- Most recorded earthquake magnitudes are concentrated between 2.5 and 3.5.
- Mean magnitude is approximately 3.12, while median magnitude is approximately 3.04.
- Only nine earthquakes have magnitudes of 5.0 or greater.
- September 2023 recorded the highest monthly count, with 229 earthquakes.
- Magnitude and depth have almost no overall linear correlation (r = -0.0079).
- The overall monthly frequency trend is not statistically significant under ordinary linear regression (p = 0.101936).

## Limitations

The dataset includes earthquakes with magnitudes of 2.5 or greater, so smaller events are not represented.

The geographic filter defines a coastal study region rather than an exact Canadian political boundary.

Earthquake magnitude types vary across records, so the estimated energy values should be interpreted as approximations.

Reported earthquake depths may contain measurement uncertainty or assigned values.

Earthquake activity can occur in temporal clusters, potentially violating the independence assumptions of ordinary linear regression. Therefore, the reported trend statistics are exploratory.

## Project Status

Data preparation, six visualizations, statistical analyses, and all 25 unit tests are complete.
