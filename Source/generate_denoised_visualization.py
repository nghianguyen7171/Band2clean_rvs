import pathlib

import matplotlib.pyplot as plt
import numpy as np

from generate_figure8 import synthesize_eeg_segment


def plot_denoised_signal(output_path: pathlib.Path) -> None:
    """Render a denoised EEG visualization and save it."""
    output_path.parent.mkdir(parents=True, exist_ok=True)

    t, clean, contaminated, corrected = synthesize_eeg_segment()

    plt.style.use("seaborn-v0_8-whitegrid")
    fig, axes = plt.subplots(3, 1, figsize=(9, 6), sharex=True, constrained_layout=True)

    highlight = (0.78, 1.12)

    axes[0].plot(t, contaminated, color="#e76f51", linewidth=1.6)
    axes[0].axvspan(*highlight, color="#e76f51", alpha=0.12)
    axes[0].set_title("Contaminated EEG with Ocular Artifact")
    axes[0].set_ylabel("Amplitude (µV)")

    axes[1].plot(t, corrected, color="#2a9d8f", linewidth=1.8, label="Denoised EEG")
    axes[1].plot(t, clean, color="#264653", linewidth=1.2, linestyle="--", alpha=0.7, label="Clean reference")
    axes[1].axvspan(*highlight, color="#f4a261", alpha=0.10)
    axes[1].legend(loc="upper right", frameon=False)
    axes[1].set_title("Denoised EEG Aligned with Reference")
    axes[1].set_ylabel("Amplitude (µV)")

    residual = corrected - clean
    axes[2].plot(t, residual, color="#577590", linewidth=1.4)
    axes[2].axhline(0.0, color="#1f1f1f", linewidth=0.8, linestyle=":")
    axes[2].axvspan(*highlight, color="#577590", alpha=0.10)
    axes[2].set_title("Residual (Denoised − Clean)")
    axes[2].set_xlabel("Time (s)")
    axes[2].set_ylabel("Residual (µV)")

    fig.savefig(output_path, dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    project_root = pathlib.Path(__file__).resolve().parent
    output_file = project_root / "img" / "denoised_eeg_signal.png"
    plot_denoised_signal(output_file)
    print(f"Saved visualization to {output_file}")
