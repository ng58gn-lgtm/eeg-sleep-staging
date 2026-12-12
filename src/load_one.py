"""Download ONE Sleep-EDF subject, read EEG + sleep-stage annotations, save a 30 s plot.

Run from the repo root:  python src/load_one.py
MNE stores the download in ~/mne_data (outside this repo), so no EEG data is ever committed.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # draw to a file, no window needed
import mne
from mne.datasets.sleep_physionet.age import fetch_data

files = fetch_data(subjects=[0], recording=[1])  # small download (~50 MB), not the full 8.1 GB
raw_path, annot_path = files[0]                   # PSG signals file + hypnogram file
raw = mne.io.read_raw_edf(raw_path, preload=True)
annot = mne.read_annotations(annot_path)           # sleep stages scored by technicians
raw.set_annotations(annot, emit_warning=False)
print(raw.info)
print(raw.ch_names)

Path("docs").mkdir(exist_ok=True)
# Only the 2 EEG channels, 30 seconds of N2 sleep (stage 2 is scored from 30750 s)
fig = raw.plot(picks=["EEG Fpz-Cz", "EEG Pz-Oz"], duration=30, start=30800,
               scalings=dict(eeg=100e-6), show=False)  # 100 µV scale so traces fit
fig.savefig("docs/raw_30s.png")
print("Saved docs/raw_30s.png")
