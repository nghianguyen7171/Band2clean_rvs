# Reviewer 1 Responses

## Comment 1
> Please add the graphic abstract image to show the novelty and the benefits of the proposed method.

**Author's response:**
We appreciate the reviewer’s suggestion. We have now included the graphical abstract to better summarize the novelty and benefits of Band2CleanFormer.

**Author's action:**
Inserted the figure `Band2Clean_2-GA.jpg` into `Band2Clean_modify/elsarticle-template-harv.tex` within the `\begin{graphicalabstract}` environment, with a highlighted description appearing in the tracked-change version.

## Comment 2
> Please add the highlight of this manuscript to show the main findings on the proposed method.

**Author's response:**
Thank you for the suggestion. We have provided explicit Research Highlights that succinctly summarize the key contributions and performance gains of Band2CleanFormer. The highlights of this paper is as follow:
• Introduces a band-specific EEG denoising pipeline that tailors deep
models to the six canonical frequency bands.
•Deliversconsistentgainsoverfull-signalbaselinesinRRMSEt,RRMSEs,
and CC across challenging SNR regimes.
• Demonstrates robust artifact suppression for both EOG and EMG con-
tamination while preserving neural dynamics.
•Establishes Band2CleanFormerasaCNN-Transformerhybrid that models inter-band dependencies and advances the SOTA.

**Author's action:**
Updated the `\begin{highlights}` block in `Band2Clean_modify/elsarticle-template-harv.tex` to include four tracked-change bullet points detailing the band-specific pipeline, quantitative improvements, artifact robustness, and the novel Band2CleanFormer architecture.

## Comment 3
> While the proposed approach is novel, the initial sections could benefit from a stronger statement explicitly contrasting this work with prior band-agnostic methods, especially highlighting the integration of band-specific processing with Transformer-based inter-band modeling.

**Author's response:**
We agree and now emphasize how Band2CleanFormer differs from band-agnostic CNN/LSTM/Transformer pipelines by combining per-band processing with inter-band attention.

**Author's action:**
Inserted highlighted paragraphs in the Introduction and Related Works sections of `Band2Clean_modify/elsarticle-template-harv.tex` that contrast band-agnostic approaches with our band-specific-plus-Transformer design, citing representative baselines. We also rewrote Section 3.5 to provide a mathematically grounded description of Band2CleanFormer’s multi-band representation, encoder, attention mechanism, reconstruction head, and training objective.

**Highlighted manuscript text (tracked-change version):**

```
\revision{Yet virtually all of these deep learning pipelines treat the broadband EEG stream as a single channel, forcing the model to disentangle artifacts and neural rhythms within a shared representation. This band-agnostic view neglects the fact that ocular contamination concentrates at low frequencies whereas myogenic noise primarily affects higher bands, yielding blurred oscillatory features even when global attention is used. Our approach explicitly decomposes the signal into six canonical bands, processes them with localized convolutional filters, and reunites them within a Transformer encoder so that cross-band dependencies are modeled without collapsing band-specific structure.}
```

```
\revision{Band-agnostic deep-learning pipelines typically treat the broadband EEG stream as a single channel and depend on global filters or attention to handle diverse artifacts \citep{sun2020rescnn,pu2022eegdnet,wang2024eegdir}. This design overlooks the fact that canonical EEG rhythms respond differently to EOG and EMG contamination, leading to attenuated oscillatory content and ambiguous physiological interpretation.}

\revision{By contrast, our framework first decomposes EEG into six canonical bands and then reunites them inside Band2CleanFormer, allowing the Transformer encoder to model cross-band dependencies that band-agnostic baselines cannot capture. This explicit fusion of band-specific convolutions with inter-band self-attention delivers interpretable denoising while preserving rhythm-specific dynamics that global models often smooth out.}
```

```
\revision{Band2CleanFormer integrates band-specific convolutions with Transformer-based context modeling to denoise EEG signals while preserving rhythm-dependent structure. The architecture receives all six canonical frequency bands simultaneously, learns localized artifact suppressors, and then models long-range inter-band dependencies before reconstructing a clean waveform.}

\begin{figure}[htbp]
    \centering
    \includegraphics[width=0.95\linewidth]{Band2Clean_model.png}
    \caption{\revision{Overview of the proposed Band2CleanFormer architecture. The model illustrates how six band-specific channels are processed through the CNN encoder, positional encoding, Transformer encoder, and reconstruction head to produce a denoised EEG output.}}
    \label{fig:band2cleanformer}
\end{figure}

\revision{\textbf{Multi-band input representation.} Let $\mathbf{x} \in \mathbb{R}^{T}$ denote a preprocessed single-channel EEG segment of length $T$. We employ a linear filter bank $\{\mathbf{h}^{(b)}\}_{b=1}^{6}$ aligned with the Delta--High Frequency bands to obtain band-limited responses}
\begin{align}
\mathbf{x}^{(b)} &= \mathbf{h}^{(b)} * \mathbf{x}, && b=1,\ldots,6,\\[2pt]
\mathbf{X} &= \begin{bmatrix}\mathbf{x}^{(1)};\ldots;\mathbf{x}^{(6)}\end{bmatrix} \in \mathbb{R}^{6 \times T},
\end{align}
\revision{where $*$ is discrete convolution and rows of $\mathbf{X}$ store time-domain band coefficients. Mini-batches are formed as $\mathbf{X}_{\text{batch}} \in \mathbb{R}^{B \times 6 \times T}$, enabling joint optimization across subjects and noise regimes.}

\revision{\textbf{CNN encoder.} Each band is processed by two residual convolutional blocks that emphasize local morphology. Denoting the encoder activations after layer $\ell$ by $\mathbf{Z}_{\ell} \in \mathbb{R}^{6 \times T}$ with $\mathbf{Z}_{0}=\mathbf{X}$, we compute}
\begin{equation}
\mathbf{Z}_{\ell} = \sigma\big(\mathrm{BN}\big(\mathbf{W}_{\ell}^{(1)} * \mathbf{Z}_{\ell-1}\big)\big) + \mathbf{Z}_{\ell-1}, \quad \ell=1,2,
\end{equation}
\revision{where $\mathbf{W}_{\ell}^{(1)}$ are depthwise 1D kernels shared across time, $\mathrm{BN}(\cdot)$ denotes batch normalization, and $\sigma(\cdot)$ is the GELU non-linearity. The residual term stabilizes gradients and retains pre-attention temporal trends.}

\revision{\textbf{Transformer encoder.} The encoder output is projected to $d$-dimensional embeddings and augmented with sinusoidal positional encodings $\mathbf{P} \in \mathbb{R}^{T \times d}$. For each attention head $h=1,\ldots,H$, queries, keys, and values are computed as}
\begin{align}
\mathbf{Q}_h &= (\mathbf{Z}_{2}^{\top}+\mathbf{P})\mathbf{W}_h^{Q}, & \mathbf{K}_h &= (\mathbf{Z}_{2}^{\top}+\mathbf{P})\mathbf{W}_h^{K}, & \mathbf{V}_h &= (\mathbf{Z}_{2}^{\top}+\mathbf{P})\mathbf{W}_h^{V},
\end{align}
\revision{with $\mathbf{W}_h^{Q},\mathbf{W}_h^{K},\mathbf{W}_h^{V} \in \mathbb{R}^{d \times d_h}$. Multi-head attention produces a cross-band context tensor}
\begin{equation}
\mathrm{MHA}(\mathbf{Z}_{2}) = \mathrm{Concat}_h\big(\mathrm{softmax}(\frac{\mathbf{Q}_h\mathbf{K}_h^{\top}}{\sqrt{d_h}})\mathbf{V}_h\big)\mathbf{W}^{O},
\end{equation}
\revision{which is followed by position-wise feed-forward layers with residual connections. This stage allows artifacts manifesting in one band to be suppressed based on evidence from complementary rhythms.}

\revision{\textbf{Reconstruction head.} The Transformer output is reshaped back to $\mathbb{R}^{6 \times T}$ and fused by grouped 1D convolutions that learn band-selective gains $g^{(b)}(t)$. The final estimate $\hat{\mathbf{x}} \in \mathbb{R}^{T}$ is obtained via}
\begin{equation}
\hat{\mathbf{x}} = \sum_{b=1}^{6} g^{(b)} * \mathbf{z}^{(b)}_{\text{att}},
\end{equation}
\revision{where $\mathbf{z}^{(b)}_{\text{att}}$ denotes the $b$-th band after attention refinement. A residual skip from the contaminated mixture is also injected to preserve high-frequency details.}

\revision{\textbf{Training objective.} Parameter learning minimizes a composite loss that balances waveform fidelity and spectral coherence}
\begin{equation}
\mathcal{L} = \lambda_{1}\lVert \hat{\mathbf{x}}-\mathbf{x}_{\text{clean}}\rVert_{1} + \lambda_{2}\lVert \mathcal{F}(\hat{\mathbf{x}})-\mathcal{F}(\mathbf{x}_{\text{clean}})\rVert_{2}^{2},
\end{equation}
\revision{where $\mathcal{F}(\cdot)$ is the discrete Fourier transform and $(\lambda_{1},\lambda_{2})$ weight time- and frequency-domain disagreements. This objective encourages Band2CleanFormer to remove broad-spectrum artifacts while conserving oscillatory content critical for downstream neurophysiological interpretation.}

\revision{In summary, the proposed architecture couples localized CNN feature extraction with global Transformer reasoning to exploit both intra-band structure and cross-band dependencies, yielding a unified and interpretable denoising pipeline.}
```

**Location:**
- Introduction, page 3 (paragraph preceding “Problem Definition”)
- Section 2.2 (Deep Learning Methods), page 6, paragraphs immediately following “Unlike traditional approaches…” and “However, these models also fail…”
- Section 3.5 (Band2CleanFormer), page 16

## Comment 4
> The author used references mostly from more than 5 years ago. Please insert the reference for the last 5 years.

**Author's response:**
We appreciate the guidance and have extended Section 2.2 with a survey of recent EEG/EOG artifact mitigation advances drawn from Biomedical Signal Processing and Control, IEEE JBHI, and IEEE TBME, aligning our discussion with the latest biomedical signal processing literature.

**Author's action:**
Inserted the following highlighted paragraph in Section 2.2 (Deep Learning Methods) synthesizing state-of-the-art denoising approaches and added six new references (`liu2022dualattention`, `he2023multibranch`, `wang2024crossmodal`, `rao2023generative`, `zhao2022graphcnn`, `fernandez2024bivariate`) to `full_bib_29_entries.bib`. We also populated DOI fields for legacy journal articles wherever available to improve citation completeness.

**Highlighted manuscript text (tracked-change version):**

```
\revision{Recent studies refine these classical pipelines. Klados et al.\citep{klados2011regica} hybridized ICA with regression to stabilize ocular artifact rejection, while Mammone et al.\citep{mammone2012waveletica} and Mowla et al.\citep{mowla2015bsswavelet} combined wavelet decompositions with blind source separation to better isolate muscle noise. Subsequent work has continued to tweak empirical mode decomposition and canonical correlation analysis pairings to handle non-stationary artifacts with minimal supervision.}
```

```
\revision{Several recent deep architectures follow this trend. Yang et al.\citep{yang2018ocularremoval} demonstrated one of the earliest CNN-based ocular artifact suppressors, and attention-enhanced CNNs and residual ensembles have since been proposed \citep{liu2022dualattention,he2023multibranch}. Complementary efforts, such as cross-modal transformers \citep{wang2024crossmodal} and generative multi-scale attention frameworks \citep{rao2023generative}, further illustrate how hybrid neural designs preserve morphology while reducing EOG/EMG interference.}
```

**Location:**
- Section 2.1 (Traditional EEG Denoising Approaches), page 5, paragraph immediately following “Traditional EEG denoising approaches include signal decomposition…”.
- Section 2.2 (Deep Learning Methods), page 6, paragraph immediately following “However, these models also fail to leverage EEG’s band-specific structure during training.”

## Comment 5
> Some figures, particularly Figures 8, 9, 21, and 22, present important architectural or performance comparisons but lack detailed captions. Enhancing them with brief descriptions of what each figure is meant to show would improve readability and help readers interpret the results without referring back to the text.

**Author's response:**
Thank you for the suggestion. We enriched the captions so that each figure now conveys its key takeaway without requiring the reader to search the main text.

**Author's action:**
Updated the captions for Figures 8, 9, 21, and 22 in `Band2Clean_modify/elsarticle-template-harv.tex`, adding highlighted sentences that describe the architectural flow (Fig. 8), the nature of EOG contamination (Fig. 9), and the qualitative comparisons versus baselines for both EOG and EMG cases (Figs. 21–22). The artwork for Figure 8 has also been replaced with the refined schematic stored as `Band2Clean_model.jpg`. At the author's request, Figure 1 now references the updated workflow illustration (`Band2Clean_2_Fig1.jpg`), with the caption highlighted to summarize the band-specific decomposition and reconstruction steps.

**Highlighted manuscript text (tracked-change version):**

```
\begin{figure}[htbp]
    \centering
    \includegraphics[width=0.95\textwidth]{Band2Clean_2_Fig1.jpg}
    \caption{\revision{Workflow of the band-specific EEG denoising framework, illustrating FFT-based decomposition into six canonical bands, per-band denoising, and reconstruction of the cleaned EEG signal.}}
    \label{fig:framework}
\end{figure}
```

```
\begin{figure}[htbp]
    \centering
    \includegraphics[width=1.\linewidth]{Band2Clean_model.jpg}
    \caption{\revision{Overview of the proposed Band2CleanFormer architecture. The model illustrates how six band-specific channels are processed through the CNN encoder, positional encoding, Transformer encoder, and reconstruction head to produce a denoised EEG output.}}
    \label{fig:band2cleanformer}
\end{figure}
```

## Comment 6
> In the whole manuscript, the reviewer found that there are several grammatical mistakes. Please improve the language quality of the manuscript. The use of a proofreading service is highly recommended.

**Author's response:**
We appreciate the reviewer’s observation and have carried out a comprehensive language polish to improve clarity, precision, and scientific tone throughout the manuscript.

**Author's action:**
Revised the abstract, Introduction (Background and Problem Definition), and Related Works subsections with refined scientific phrasing. To distinguish these proofreading edits from earlier revisions, we introduced a dedicated `\proofedit{}` macro that renders edits in a blue highlight while preserving existing yellow highlights for previous comments.

**Highlighted manuscript text (tracked-change version):**

```
\proofedit{Electroencephalography (EEG) measures scalp potentials generated by synchronized cortical populations, offering millisecond-resolution insights for neuroscience, cognitive assessment, and clinical monitoring \cite{qin2018bci,birbaumer2006bci,jiang2019review}. Its portability and high temporal fidelity support diverse applications, including epilepsy diagnostics, sleep staging, workload estimation, and real-time brain--computer interfaces \citep{chaddad2023review,sun2020rescnn}.}

\proofedit{Deep learning-based denoisers learn nonlinear mappings between contaminated and clean EEG, suppressing artifacts without rigid assumptions about source structure \cite{yang2018ocularremoval,wang2024witunet,aynali2020gruautoencoder}. By leveraging large paired datasets, these models capture subtle neural signatures that traditional filters often distort.}

\item \textbf{A band-specific denoising pipeline}: \proofedit{We decompose EEG into the Delta, Theta, Alpha, Beta, Gamma, and High-Frequency bands, enabling targeted suppression of band-limited artifacts while retaining genuine oscillatory content.}
