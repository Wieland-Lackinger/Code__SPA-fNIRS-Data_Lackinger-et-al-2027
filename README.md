# A multi-participant resting-state SPA-fNIRS neuroimaging dataset incorporating 32 systemic physiological signals and a peripheral finger fNIRS measurement
This dataset comprises 10-minute resting-state measurements from 10 healthy adults (6 men and 4 women, aged 26–61 years). Participants were seated and instructed to fixate on a cross and breathe through their nose. fNIRS signals were acquired using the NIRSport2 system (NIRx) at two wavelengths (760 and 850 nm) and a sampling frequency of 20.161290322580644 Hz. The optode montage comprised 39 long and seven short channels covering the frontal, temporoparietal and occipital regions bilaterally. An additional short channel was placed on the right index finger.


## Data organisation
The dataset is organised according to the Brain Imaging Data Structure (BIDS), with one SNIRF file per participant. The fNIRS data comprise raw light intensities and relative changes in oxyhaemoglobin and deoxyhaemoglobin concentrations. The 32 systemic physiological signals are stored as auxiliary time series (`aux`). Data quality assessments are provided in the folder "sourcedata".


## Calculation of fNIRS data quality parameters
For each fNIRS channel across all measurements, the signal-to-noise ratio (SNR), scalp coupling index (SCI) [1], and peak spectral power (PSP) [2] were calculated using the respective functions of the Cedalion toolbox [3], which is a toolbox for fNIRS data processing. All three parameters are calculated from the raw fNIRS signal (intensity). The SNR is defined as the ratio of the temporal mean to the temporal standard deviation of the whole signal and evaluates the relative signal stability. The SCI is a measure for the synchrony of the cardiac component between the two signals (760 nm and 850 nm) of a channel. To determine the SCI, the signals are first band-pass filtered (fmin = 0.5 Hz, fmax = 2.5 Hz) to focus on the cardiac component, and then z-normalised to account for different signal levels. The resulting signals are divided into non-overlapping windows (window size: 5 s), and the zero-lag cross-correlation (Pearson correlation) is then calculated for these windows. For calculating PSP, the first three steps are the same as for SCI. However, here, the cross-correlation is calculated for all possible lags. The cross-correlation is then normalised by the signal energies and the number of overlapping samples to account for signal amplitudes and the smaller number of pairs of values for higher lags, and multiplied by a Hamming window to reduce spectral leakage. Afterwards, the power spectrum was obtained by computing the normalised squared magnitude of the Fourier transform of the cross-correlation. The PSP corresponds to the highest value in this power spectrum. Therefore, it shows how pronounced the shared cardiac component of the two signals from the two wavelengths is.


## Notes
- Due to a hardware malfunction in detector D08, channels S13D08, S14D08, S15D08, and S16D08 are compromised due to a hardware fault and must be excluded from all analyses.
- The signals from the Radical-7, LifeSense and SOMNOtouch NIBP were synchronised manually, which generally yielded a temporal alignment error of less than 1 second. Consider the additional synchronisation errors produced by the respective devices' internal preprocessing and by measuring at different anatomical sites.
- In the text of the corresponding article, we use the European nomenclature for oxy- and deoxyhaemoglobin concentrations: [O2Hb] and [HHb]. Cedalion uses the US nomenclature: [HbO] and [HbR].
- The names of the AUX signals in the .snirf file are the same as in the article. For example, the pulse rate (PR) measured by the Radical-7 device is named "Radical-7_PR".


## Article citation
[XXXXXXXXXXX]


## Analysis code
[XXXXXXXXXXX]


## Ethics approval
The experimental protocol and open data sharing were approved by the Ethics Committee of the Canton of Zurich (ethics approval code: BASEC-Nr. 2021-00393). Furthermore, written consent for open data sharing was obtained from all participants and approved by the Data Governance Board of the University Hospital Zurich.


## References
[1] Hernandez, S.M. and L. Pollonini, NIRSplot: A Tool for Quality Assessment of fNIRS Scans. 2020: p. BM2C.5.<br>
[2] Pollonini, L., H. Bortfeld, and J.S. Oghalai, PHOEBE: a method for real time mapping of optodes-scalp coupling in functional near-infrared spectroscopy. Biomed Opt Express, 2016. 7(12): p. 5104-5119.<br>
[3] Middell, E., et al., Cedalion tutorial: a Python-based framework for comprehensive analysis of multimodal fNIRS and DOT from the lab to the everyday world. Neurophotonics, 2026. 13(Suppl 3): p. S32602.
