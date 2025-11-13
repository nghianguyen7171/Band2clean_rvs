import pathlib

import matplotlib.pyplot as plt
import numpy as np


def _gaussian_kernel(size: int, sigma: float) -> np.ndarray:
    """Create a normalized 1D Gaussian kernel."""
    half = size // 2
    x = np.linspace(-half, half, size)
    kernel = np.exp(-0.5 * (x / sigma) ** 2)
    return kernel / kernel.sum()


def synthesize_eeg_segment(fs: int = 256, duration: float = 2.0) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Generate synthetic clean, contaminated, and corrected EEG segments."""
    t = np.linspace(0, duration, int(fs * duration), endpoint=False)

    clean = (
        0.6 * np.sin(2 * np.pi * 10 * t)
        + 0.35 * np.sin(2 * np.pi * 18 * t + np.pi / 6)
        + 0.2 * np.sin(2 * np.pi * 6 * t + np.pi / 4)
        + 0.05 * np.random.default_rng(42).normal(size=t.size)
    )

    artifact = 0.7 * np.exp(-((t - 0.95) ** 2) / 0.01) * np.sin(2 * np.pi * 2 * t)
    contaminated = clean + artifact

    kernel = _gaussian_kernel(size=(int(fs * 0.4) | 1), sigma=fs * 0.12)
    baseline = np.convolve(contaminated, kernel, mode="same")
    corrected = contaminated - baseline

    return t, clean, contaminated, corrected


def plot_eeg_segment(output_path: pathlib.Path) -> None:
    """Create an illustrative EEG segment figure and save it to output_path."""
    output_path.parent.mkdir(parents=True, exist_ok=True)

    t, clean, contaminated, corrected = synthesize_eeg_segment()

    plt.style.use("seaborn-v0_8-whitegrid")
    fig, axes = plt.subplots(2, 1, figsize=(9, 5), sharex=True, constrained_layout=True)

    highlight = (0.75, 1.15)

    axes[0].plot(t, clean, color="#2a9d8f", linewidth=2, label="Clean EEG (reference)")
    axes[0].plot(t, contaminated, color="#e76f51", linewidth=1.5, alpha=0.85, label="Contaminated EEG")
    axes[0].axvspan(*highlight, color="#e76f51", alpha=0.12, label="Artifact burst")
    axes[0].set_ylabel("Amplitude (µV)")
    axes[0].legend(loc="upper right", frameon=False)
    axes[0].set_title("Illustrative EEG Segment with Ocular Artifact Burst")

    axes[1].plot(t, clean, color="#264653", linewidth=1.5, linestyle="--", alpha=0.7, label="Clean reference")
    axes[1].plot(t, corrected, color="#2a9d8f", linewidth=2, label="Corrected EEG")
    axes[1].set_xlabel("Time (s)")
    axes[1].set_ylabel("Amplitude (µV)")
    axes[1].axvspan(*highlight, color="#f4a261", alpha=0.12)
    axes[1].legend(loc="upper right", frameon=False)
    axes[1].set_title("Corrected Signal After Baseline Subtraction")

    fig.savefig(output_path, dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    project_root = pathlib.Path(__file__).resolve().parent
    output_file = project_root / "img" / "figure8_eeg_segment.png"
    plot_eeg_segment(output_file)
    print(f"Saved figure to {output_file}")
