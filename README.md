Afreen Babar  
December 12, 2026

# ESC 113 Project 1 | Earthquake frequency, magnitude and depth

How often did sizeable earthquakes occur, how deep were they and which events warrant closer review?

## Data

USGS ANSS Comprehensive Earthquake Catalog (ComCat), global M4.5+ rolling 30-day [CSV feed](https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_month.csv). Use the included unmodified 4.5_month.csv for the November 12 to December 12, 2026 UTC snapshot. A new download covers a different window.

## Run

Use Python 3.12 with pandas 3.0.1, NumPy 2.3.5 and Pillow 13.0.0. From this directory run

    python -m pip install pandas==3.0.1 numpy==2.3.5 Pillow==13.0.0
    python earthquakes.py

The terminal shows the input checks, statistics, category counts, extreme events and event screen. The four numbered PNGs in figures correspond to the discussion in report.pdf. Printed interpretations refer to this snapshot.

## Findings

Of 496 earthquakes, 332 were below magnitude 5 and 352 were shallow. The strongest was M7.4 near Attu Station at 10 km depth. The magnitude and depth filter retained 115 events. The catalog alone cannot establish local damage.
