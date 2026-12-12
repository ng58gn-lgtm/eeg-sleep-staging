# eeg-sleep-staging

## Goal
This project classifies sleep stages (Wake, N1, N2, N3, REM) automatically from overnight EEG recordings.
It works on 30-second EEG epochs, starting with a classical band-power baseline and moving on to a 1D convolutional neural network.
I am building it to learn PyTorch hands-on with real biomedical signals.

## Data
[Sleep-EDF Database Expanded](https://physionet.org/content/sleep-edfx/1.0.0/) on PhysioNet: 197 whole-night recordings with EEG at 100 Hz (Fpz-Cz and Pz-Oz) and hypnograms scored by sleep technicians.
The data is downloaded per subject with `mne.datasets.sleep_physionet` and is never committed to this repository (see `.gitignore`).

## Quick start
```
python src/load_one.py
```
Downloads one subject and saves a 30-second EEG plot:

![30 seconds of raw EEG](docs/raw_30s.png)

## Status
Week 1, loading data.
