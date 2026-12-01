"""Helper functions for preprocessing example notebooks"""

import sys
from dataclasses import dataclass
from pathlib import Path

import matplotlib
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from cycler import cycler

ENCODING = "latin-1"  # the unit "µV" is stored as a single latin-1 byte
TIME_FORMAT = "%d.%m.%Y %H:%M:%S,%f"
DATA_DIR = Path(__file__).parent / "example_data"
PALETTE = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6"]  # fixed series order
SERIES_COLOR = PALETTE[0]
TEXT_SECONDARY = "#52514e"
GRID_COLOR = "#e4e3df"


@dataclass
class Signal:
    """Help class to to store a time series signal"""
    name: str
    signal_type: str
    start_time: pd.Timestamp
    sample_rate: float  # Hz
    unit: str
    data: pd.Series  # values indexed by timestamp


def read_somnotouch(path: str | Path) -> Signal:
    """Read one exported signal file into a Signal."""
    path = Path(path)

    print(f"reading file {path}")
    
    header = {}
    with open(path, encoding=ENCODING) as f:
        for n_header_lines, line in enumerate(f, start=1):
            line = line.strip()
            if line == "Data:":
                break
            if ":" in line:
                key, value = line.split(":", 1)
                header[key.strip()] = value.strip()

    df = pd.read_csv(
        path,
        sep=";",
        skiprows=n_header_lines,
        header=None,
        names=["time", "value"],
        encoding=ENCODING,
        skipinitialspace=True,
    )
    df["time"] = pd.to_datetime(df["time"], format=TIME_FORMAT)

    values = df["value"]
    if values.dtype == object:  # e.g. body position: "Supine", "Standing", ...
        values = values.str.strip().astype("category")
    data = pd.Series(values.to_numpy(), index=pd.DatetimeIndex(df["time"], name="time"), name="value")

    expected = int(header.get("Length", len(data)))
    if expected != len(data):
        print(f"warning: {path.name}: header says {expected} samples, found {len(data)}")

    return Signal(
        name=path.stem.split(" - ")[0].strip(),
        signal_type=header.get("Signal Type", ""),
        start_time=pd.to_datetime(header["Start Time"], format="%m/%d/%Y %I:%M:%S %p"),
        sample_rate=float(header["Sample Rate"]),
        unit=header.get("Unit", ""),
        data=data,
    )



def load(name: str, data_dir: str | Path = DATA_DIR) -> Signal:
    """Read a single signal by name, e.g. loa d("ECG2")."""
    (path,) = Path(data_dir).glob(f"{name} - *.txt")
    return read_somnotouch(path)


def segment(signal: Signal, start: str, seconds: float) -> np.ndarray:
    """Samples of `signal` from wall-clock time `start` (e.g. "16:30:00") on, `seconds` long."""
    t0 = pd.Timestamp(f"{signal.data.index[0].date()} {start}")
    i0 = signal.data.index.searchsorted(t0)
    return signal.data.iloc[i0 : i0 + round(seconds * signal.sample_rate)].to_numpy().astype(float)


def use_style():
    """Matplotlib defaults matching plot_signal: recessive axes and grid, fixed series colors."""
    plt.rcParams.update({
        "axes.prop_cycle": cycler(color=PALETTE),
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": GRID_COLOR,
        "axes.grid": True,
        "axes.grid.axis": "y",
        "axes.axisbelow": True,
        "axes.titlesize": 10,
        "axes.titlelocation": "left",
        "axes.labelsize": 8,
        "axes.labelcolor": TEXT_SECONDARY,
        "grid.color": GRID_COLOR,
        "grid.linewidth": 0.8,
        "xtick.color": TEXT_SECONDARY,
        "ytick.color": TEXT_SECONDARY,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "xtick.major.size": 0,
        "ytick.major.size": 0,
        "legend.frameon": False,
        "legend.fontsize": 8,
        "lines.linewidth": 1,
        "figure.figsize": (10, 3.5),
        "figure.constrained_layout.use": True,
    })


def _style_axes(ax):
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(GRID_COLOR)
    ax.tick_params(colors=TEXT_SECONDARY, labelsize=8, length=0)
    ax.grid(axis="y", color=GRID_COLOR, linewidth=0.8)
    ax.set_axisbelow(True)