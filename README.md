## Code corresponding to the article
# A multi-participant resting-state SPA-fNIRS neuroimaging dataset incorporating 32 systemic physiological signals and a peripheral finger fNIRS measurement

## Data quality assessment
- `SNR_SCI_PSP.ipynb` assesses fNIRS signal quality for one participant using the signal-to-noise ratio (SNR), scalp coupling index (SCI), and peak spectral power (PSP). Heatmaps, scalp maps, and time series show how signal quality varies across channels and over time.
- `SNR_SCI_PSP_overview.py` exports a CSV summary for all participants. It lists the number of channels passing the SNR threshold at each wavelength and groups channels by the percentage of clean recording time based on SCI alone and on SCI combined with PSP.
- `Plots_DataQualiAss_AUG.ipynb` plots recorded and calculated physiological signals and motion data for one participant. It highlights gaps in the time series and reports the percentage of missing data for each signal.

## Notes
- Please make sure, that you have installed Cedalion (https://doc.ibs.tu-berlin.de/cedalion/doc/dev/getting_started/installation.html) as all code relies on Cedalion functions.<br>
  Cedalion version: 25.1.1.dev105+ge062d3941.d20260522
- The notebooks also use Jupyter, Matplotlib, pandas, seaborn, and xarray.
- The Code is written for Windows. Please consider this for example when inserting the path of your base directory.
- Signal names match those used in the article.
- Python version: 3.11.15

## Article citation
[XXXXXXXXXXX]
