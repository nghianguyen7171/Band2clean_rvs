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
    "#e76f51",
    "#f4a261",
    "#e9c46a",
    "#2a9d8f",
    "#264653",
    "#1d3557",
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


def plot_contaminated(output_path: pathlib.Path, t: np.ndarray, contaminated: np.ndarray, highlight: tuple[float, float]) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.style.use("seaborn-v0_8-whitegrid")
    fig, ax = plt.subplots(figsize=(9, 3))
    ax.plot(t, contaminated, color="#e76f51", linewidth=1.4, label="Contaminated EEG")
    ax.axvspan(*highlight, color="#e76f51", alpha=0.08)
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Amplitude (µV)")
    ax.set_title("Contaminated EEG Signal")
    ax.legend(loc="upper right", frameon=False)
    fig.tight_layout()
    fig.savefig(output_path, dpi=300)
    plt.close(fig)


def plot_clean(output_path: pathlib.Path, t: np.ndarray, clean: np.ndarray) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.style.use("seaborn-v0_8-whitegrid")
    fig, ax = plt.subplots(figsize=(9, 3))
    ax.plot(t, clean, color="#2a9d8f", linewidth=1.6, label="Noise-Free EEG")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Amplitude (µV)")
    ax.set_title("Noise-Free EEG Signal")
    ax.legend(loc="upper right", frameon=False)
    fig.tight_layout()
    fig.savefig(output_path, dpi=300)
    plt.close(fig)


def plot_bands(output_path: pathlib.Path, t: np.ndarray, contaminated: np.ndarray, fs: int, highlight: tuple[float, float]) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.style.use("seaborn-v0_8-whitegrid")
    fig, axes = plt.subplots(2, 3, figsize=(12, 5), sharex=True)
    axes = axes.flatten()
    for idx, (label, low, high) in enumerate(BANDS):
        signal = bandpass_fft(contaminated, fs, low, high)
        ax = axes[idx]
        ax.plot(t, signal, color=PALETTE[idx % len(PALETTE)], linewidth=1.1)
        ax.axvspan(*highlight, color=PALETTE[idx % len(PALETTE)], alpha=0.08)
        ax.set_title(label, fontsize=10)
        if idx >= 3:
            ax.set_xlabel("Time (s)")
        if idx % 3 == 0:
            ax.set_ylabel("Amplitude (µV)")
    fig.suptitle("Band-Limited Signals After FFT/iFFT Decomposition", fontsize=14, fontweight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    fig.savefig(output_path, dpi=300)
    plt.close(fig)


def plot_reconstructed(output_path: pathlib.Path, t: np.ndarray, clean: np.ndarray, corrected: np.ndarray, highlight: tuple[float, float]) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.style.use("seaborn-v0_8-whitegrid")
    fig, ax = plt.subplots(figsize=(9, 3))
    ax.plot(t, corrected, color="#264653", linewidth=1.4, label="Reconstructed / Denoised")
    ax.plot(t, clean, color="#2a9d8f", linewidth=1.0, linestyle="--", alpha=0.65, label="Clean Reference")
    ax.axvspan(*highlight, color="#264653", alpha=0.06)
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Amplitude (µV)")
    ax.set_title("Reconstructed EEG Signal")
    ax.legend(loc="upper right", frameon=False)
    fig.tight_layout()
    fig.savefig(output_path, dpi=300)
    plt.close(fig)


def main() -> None:
    project_root = pathlib.Path(__file__).resolve().parent
    output_dir = project_root / "img"
    output_dir.mkdir(parents=True, exist_ok=True)

    fs = 256
    t, clean, contaminated, corrected = synthesize_eeg_segment(fs=fs)
    highlight = (0.75, 1.15)

    plot_contaminated(output_dir / "figure1_contaminated.png", t, contaminated, highlight)
    plot_clean(output_dir / "figure1_clean.png", t, clean)
    plot_bands(output_dir / "figure1_bands.png", t, contaminated, fs, highlight)
    plot_reconstructed(output_dir / "figure1_reconstructed.png", t, clean, corrected, highlight)

    print("Saved figures:")
    for name in ("figure1_contaminated.png", "figure1_clean.png", "figure1_bands.png", "figure1_reconstructed.png"):
        print(f" - {output_dir / name}")


if __name__ == "__main__":
    main()
