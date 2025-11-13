import pathlib

import matplotlib.pyplot as plt
import numpy as np

from generate_figure8 import synthesize_eeg_segment


BANDS = (
    ("Delta (0.5–4 Hz)", 0.5, 4.0),
    ("Theta (4–8 Hz)", 4.0, 8.0),
    ("Alpha (8–13 Hz)", 8.0, 13.0),
    ("Beta (13–30 Hz)", 13.0, 30.0),
    ("Gamma (30–45 Hz)", 30.0, 45.0),
    ("High (45–128 Hz)", 45.0, 128.0),
)

PALETTE = (
    "#264653",
    "#2a9d8f",
    "#e9c46a",
    "#f4a261",
    "#e76f51",
    "#8d99ae",
)


def bandpass_fft(signal: np.ndarray, fs: int, low: float, high: float) -> np.ndarray:
    """Band-limit `signal` to frequencies within [low, high) using FFT masking."""
    spectrum = np.fft.rfft(signal)
    freqs = np.fft.rfftfreq(signal.size, d=1 / fs)

    mask = np.ones_like(freqs, dtype=bool)
    if low is not None:
        mask &= freqs >= low
    if high is not None:
        mask &= freqs < high

    filtered = np.zeros_like(spectrum)
    filtered[mask] = spectrum[mask]
    return np.fft.irfft(filtered, n=signal.size)


def plot_ground_truth_bands(output_path: pathlib.Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    fs = 256
    t, clean, _, _ = synthesize_eeg_segment(fs=fs)
    highlight = (0.75, 1.15)

    plt.style.use("seaborn-v0_8-whitegrid")
    fig, axes = plt.subplots(2, 3, figsize=(12, 5), sharex=True)
    axes = axes.flatten()

    for idx, (label, low, high) in enumerate(BANDS):
        band_signal = bandpass_fft(clean, fs, low, high)
        ax = axes[idx]
        color = PALETTE[idx % len(PALETTE)]
        ax.plot(t, band_signal, color=color, linewidth=1.2)
        ax.axvspan(*highlight, color=color, alpha=0.08)
        ax.set_title(label, fontsize=10)
        if idx % 3 == 0:
            ax.set_ylabel("Amplitude (µV)")
        else:
            ax.set_yticklabels([])
        if idx >= 3:
            ax.set_xlabel("Time (s)")
        if idx < 3:
            plt.setp(ax.get_xticklabels(), visible=False)

    fig.suptitle("Ground-Truth Band Inputs (Clean EEG)", fontsize=14, fontweight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    fig.savefig(output_path, dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    project_root = pathlib.Path(__file__).resolve().parent
    output_file = project_root / "img" / "ground_truth_bands.png"
    plot_ground_truth_bands(output_file)
    print(f"Saved ground-truth band visualization to {output_file}")
