# Preprocessing Example Notebooks

Jupyter notebooks that illustrate common preprocessing methods for biomedical sensor data (ECG, PPG, SpO2,
accelerometer), using real example recordings.

## Notebooks

| Notebook | Topic |
|---|---|
| `01_fourier_psd` | Fourier transform, power spectral density, Welch's method, effect of windows |
| `02_resampling` | Up- and downsampling, FFT vs. polyphase resampling |
| `03_sampling_aliasing` | Sampling theorem, aliasing of the cardiac component |
| `04_frequency_filtering` | Low-, high- and bandpass filters, filter characteristics, phase shift and `filtfilt` |
| `05_time_frequency` | Spectrograms and wavelet transform |
| `06_moving_average_median` | Moving average vs. median filter |
| `07_savitzky_golay` | Savitzky–Golay smoothing and derivatives |
| `08_imu_preprocessing` | Preprocessing chest accelerometer data from the EmoWear dataset |
| `09_neurokit_features` | Using neurokit to extract features from time series |

Shared helpers (file reader, plot style) are in `biosignal.py`. The notebooks import it from the project folder,
so start Jupyter from the project folder or from `notebooks/`.

## Datasets

`example_data/` contains two datasets:

- **`ibs/`**: one recording with a SOMNOtouch NIBP device. Channels: ECG (3 leads, 256 Hz), Pleth (128 Hz),
  Puls and SpO2 (4 Hz). Each channel is a text file with a short header followed by the samples.
- **`EmoWear/`**: a subset of the [EmoWear dataset (Rahmani et al., 2024)](https://doi.org/10.5281/zenodo.10407278),
  including accelerometer data from IMUs worn on the chest.


## Setup

Python 3.11 or newer is required. Choose either uv or conda.

### uv

```bash
uv venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
uv pip install -r requirements.txt
```

### conda

```bash
conda env create -f environment.yml
conda activate biomedsens
```

### Example data

The example data are shipped as `example_data.zip` (67 MB, 490 MB extracted) and must be extracted before running
the notebooks. Extract it in the project folder:

```bash
unzip example_data.zip           # Windows PowerShell: Expand-Archive example_data.zip -DestinationPath .
```

The archive already contains the folder `example_data/`. When extracting with a file manager, choose the project
folder as the destination, not a new folder named `example_data`. Otherwise, the files end up in
`example_data/example_data/` and the notebooks will not find them.

### Run the notebooks

In VS Code, open a notebook and select the `.venv` or `biomedsens` environment as the kernel.

Figures are static by default. For zoomable figures, uncomment `%matplotlib widget` in the first code cell of a
notebook (requires `ipympl`, which is included in both setups).
