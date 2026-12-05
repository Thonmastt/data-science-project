# Laptop Prices, RAM and CPU Frequency

**Ran Fanshuo · CISC7204 · Individual portfolio extension**

## Research question
How do laptop prices vary across RAM groups, and how strongly is normalized CPU frequency associated with price in the supplied sample?

## Source and permissions
The 238-row processed laptop dataset is supplied by [IBM Skills Network](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-Coursera/laptop_pricing_dataset_mod2.csv), used in the actual CISC7204 Assignment 01 exercises. This is educational sample data, not a current laptop catalogue. The file contains normalized CPU frequency and a price-derived bin.

An explicit unrestricted redistribution license for this course dataset was not established. **Raw CSV is not included in the public upload pack.** `fetch_data.py` retrieves it from the original provider for authorized educational analysis, subject to provider terms. Provider rights remain with their owners; public availability is not a new license. This repository publishes a new analysis script and aggregate charts, not the course exercise statements. No general license is imposed on third-party content.

## Methods and tools
Python 3.12, pandas and Matplotlib. Inspect required fields, reject missing values or nonpositive prices, summarize price by RAM group, draw a box plot with group sizes and a CPU–price scatter plot coloured by RAM. Pearson correlations summarize linear association. `Price-binned` is derived from the target and is never used as an explanatory feature.

## Findings
The sample contains **238 laptops**; the overall median price is **1,333 dataset units**. Median prices are **888** for 4 GB (n=33), **1,396** for 8 GB (n=184), and **2,355** for 16 GB (n=14). The 6 GB group has a median of 811.5 (n=6), so the pattern is not strictly monotonic.

![Price distributions by RAM group, including sample sizes](images/price_by_ram.png)

CPU frequency and price have Pearson **r = 0.367**; RAM and price have **r = 0.549**. These are descriptive associations, not estimates of upgrade effects.

![Normalized CPU frequency versus laptop price, coloured by RAM](images/cpu_vs_price.png)

Machine-readable outputs: [summary](results/summary.json) and [group statistics](results/price_by_ram.csv).

## Limitations
Group sizes are very unequal: the 12 GB group contains only one row. Manufacturer, storage and other specifications may confound associations. Prices use the course file's units; no unsupported currency conversion is applied. The sample is small and dated and does not represent current retail prices. Normalized frequency is unitless. No causal, forecasting or population claim is made.

## Reproduce
Use Python 3.12 in a virtual environment, then run from the repository root:

```bash
python -m pip install -r requirements.txt
python fetch_data.py
python analysis.py
```

The data download needs internet. Results are written to `results/` and PNGs to `images/`. The raw `data/laptops.csv` stays local and is ignored by Git. Outputs were reproduced locally during preparation; an isolated fresh dependency installation has not been tested.

## Contribution and status
The underlying course exercises are Assignment 01 work by Ran Fanshuo, based on IBM Skills Network materials. This concise descriptive script, README and charts are a **new AI-assisted portfolio extension**, not an unchanged original assignment. The original assignment code excerpts are in [assignment-01](https://github.com/Thonmastt/assignment-01).

Local analysis complete. Manual publication and live link verification pending. Classmate review and a feedback-based commit are pending.
