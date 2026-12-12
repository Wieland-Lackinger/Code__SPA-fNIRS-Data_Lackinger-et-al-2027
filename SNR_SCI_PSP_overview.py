import csv
import numpy as np

import cedalion.sigproc.quality as quality
from cedalion import units
from cedalion.io.snirf import read_snirf

# @User: Set variables
# This code is customized to the sourcedata directory.
# Please use as base_directory: "...\SPA-fNIRS-Data_Lackinger-et-al-2027\sourcedata".
base_directory = r"..."
# Please set the name without file name extension. For example 'data_quali_metrics'.
# The CSV-file will be created in the sourcedata directory.
csv_name = '..'

snr_threshold = 10
sci_threshold = 0.8
psp_threshold = 0.1
window_length = 5*units.s

# -------------------------------------------------------------------------------------
# -------------------------------------------------------------------------------------
csv_path = rf"{base_directory}\{csv_name}.csv"
participant_number = ['01', '02', '03', '04', '05', '06', '07', '08', '09', '10']
days =               ['03', '05', '06', '06', '06', '08', '08', '11', '13', '13']

with open(csv_path, mode='w', newline='', encoding='utf-8') as csv_file:
    writer = csv.writer(csv_file, delimiter=';')

    # header of csv-file
    header = [
        "Participant",
        "SNR 760nm number of channels passed",
        "SNR 850nm number of channels passed",
        "SCI numbers of channels with clean time from 85% to 100%",
        "SCI numbers of channels with clean time from 70% to 85%",
        "SCI numbers of channels with clean time from 0% to 70%",
        "SCIxPSP numbers of channels with clean time from 85% to 100%",
        "SCIxPSP numbers of channels with clean time from 70% to 85%",
        "SCIxPSP numbers of channels with clean time from 0% to 70%"]
    writer.writerow(header)

    for pn in participant_number:
        d = days[int(pn)-1]

        path_to_snirf_file = (base_directory+rf"\2025-05-{d}_P{pn}\2025-05-{d}_P{pn}.snirf")
        recordings = read_snirf(path_to_snirf_file)
        rec = recordings[0]

        # SNR
        snr, snr_mask = quality.snr(rec["amp"], snr_threshold)
        n_snr_passed_760 = np.count_nonzero(snr_mask.sel(wavelength=760).values)
        n_snr_passed_850 = np.count_nonzero(snr_mask.sel(wavelength=850).values)

        print('\n\n')
        print('---------------------------------------------')
        print(f'Participant P{pn}')
        print('  SNR: number of channels passed')
        print(f'    760 nm : {n_snr_passed_760}')
        print(f'    850 nm : {n_snr_passed_850}\n')

        # SCI
        sci, sci_mask = quality.sci(rec["amp"], window_length, sci_threshold)
        perc_time_clean = sci_mask.sum(dim="time") / len(sci.time)
        n_SCI_85to100 = np.count_nonzero((perc_time_clean.values >= 0.85) & (perc_time_clean.values <= 1))
        n_SCI_70to85 = np.count_nonzero((perc_time_clean.values >= 0.70) & (perc_time_clean.values < 0.85))
        n_SCI_0to70 = np.count_nonzero(perc_time_clean.values < 0.70)

        print('  SCI: numbers of channels with clean time')
        print(f'    from 85% to 100% : {n_SCI_85to100}')
        print(f'    from 70% to 85%  : {n_SCI_70to85}')
        print(f'    from 0% to 70%   : {n_SCI_0to70}\n')

        # SCI x PSP
        psp, psp_mask = quality.psp(rec["amp"], window_length, psp_threshold)
        sci_x_psp_mask = sci_mask & psp_mask
        perc_time_clean = sci_x_psp_mask.sum(dim="time") / len(sci.time)
        n_SCIxPSP_85to100 = np.count_nonzero((perc_time_clean.values >= 0.85) & (perc_time_clean.values <= 1))
        n_SCIxPSP_70to85 = np.count_nonzero((perc_time_clean.values >= 0.70) & (perc_time_clean.values < 0.85))
        n_SCIxPSP_0to70 = np.count_nonzero(perc_time_clean.values < 0.70)

        print('  SCIxPSP numbers of channels with clean time')
        print(f'    from 85% to 100% : {n_SCIxPSP_85to100}')
        print(f'    from 70% to 85%  : {n_SCIxPSP_70to85}')
        print(f'    from 0% to 70%   : {n_SCIxPSP_0to70}')

        # write row in csv-file
        row = ['P' + pn,
               n_snr_passed_760, n_snr_passed_850,
               n_SCI_85to100, n_SCI_70to85, n_SCI_0to70,
               n_SCIxPSP_85to100, n_SCIxPSP_70to85,n_SCIxPSP_0to70]
        writer.writerow([str(value) for value in row])

print('\n\n')