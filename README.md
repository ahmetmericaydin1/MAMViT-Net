# MAMViT-Net

Source-code release for the MAMViT-Net major-revision experiments on B-mode liver ultrasound (HCC vs. hemangioma). The repository contains cleared Jupyter notebooks, configuration embedded in the original research code, and reproducibility instructions. No trained weights, patient records, images, predictions, result tables, figures or executed cell outputs are distributed.

## Notebook workflow

| Notebook | Purpose |
| --- | --- |
| `01_MAMViT_Revision_Setup_Audit.ipynb` | Download the official SMC-LUD archive, verify files and audit the original partition. |
| `02_MAMViT_Master_Experiments.ipynb` | Reconstruct the frozen grouped split; train and evaluate 29 runs, including five-seed primary models, validation-only ablations, and benchmark networks; measure efficiency and produce interpretable visualizations. |
| `03_MAMViT_Additional_Evaluation.ipynb` | Inference-only analysis, same-source caliper cohort verification, patient-cluster comparisons, robustness checks, interventions, Grad-CAM and optional verified external classification. |
| `04_MAMViT_External_Eligibility_Localization.ipynb` | TCIA diagnosis eligibility audit, exploratory external lesion localization using AUL annotations, and optional expert SMC-LUD masks. No training. |

## 1. Environment

The revision was executed on Linux with Python 3.10, PyTorch 2.8.0 (CUDA 12.8), torchvision 0.23.0 and an NVIDIA RTX 5080. A CUDA-capable GPU with BF16 support is required by the original training configuration. The notebooks enforce CUDA for model experiments. Use adequate GPU memory and reserve at least 40 GB of free disk space as a planning allowance for the dataset, weights and temporary checkpoints; actual requirements depend on the hardware and archives.

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install torch==2.8.0 torchvision==0.23.0 --index-url https://download.pytorch.org/whl/cu128
python -m pip install -r requirements.txt
python verify_notebooks.py
jupyter lab
```

The package versions recorded in the original audit are pinned where available. Other dependencies are minimum-version requirements, not a fully captured historical lockfile. For a different CUDA environment, install a matching supported PyTorch/torchvision pair; changing the environment can change numerical reproducibility.

## 2. Working directory and data

Launch Jupyter from the repository root. All notebooks default to a shared `MAMViT_Revision/` working directory. Alternatively, set an absolute path before starting Jupyter:

```bash
export MAMVIT_ROOT="$HOME/MAMViT_Revision"
jupyter lab
```

Obtain the data directly from their original publishers. Observe source license, ethical and publication conditions:

- **SMC-LUD**: [dataset](https://doi.org/10.6084/m9.figshare.31112716), [data descriptor](https://doi.org/10.1038/s41597-026-07023-7). The original release is for non-commercial research. Notebook 01 downloads the archive or accepts locally supplied source archives under `dataset/downloads/`. No data are hosted here.
- **Frozen partition provenance**: [RiLC-Net](https://doi.org/10.3390/bioengineering13121561). Only the frozen partition plan is reused. No RiLC models, weights or scores are included or used by this code.
- **AUL**: [dataset](https://doi.org/10.5281/zenodo.7272660), [publication](https://doi.org/10.1093/bib/bbac569). Follow the provider's author-contact and acknowledgement requirements before manuscript use. The localization analysis does not equate benign/malignant labels with hemangioma/HCC diagnoses.
- **TCIA**: [collection](https://doi.org/10.7937/TCIA.2021.v4z7-tc39). The included eligibility audit does not assume unspecified benign diagnoses are hemangioma.

## 3. Execution and reproducibility

Open notebooks in numeric order, use a fresh kernel for each, and run all cells. Notebook 01 audits the original split without training. The original split is not used as an approved training partition: Notebook 02 independently reconstructs and checks the frozen patient-folder/hash-group partition used for retrospective revision experiments. It must pass the full identity and grouping checks prior to training. If an archive version, manifest or grouping digest differs, the code stops; do not alter a digest simply to force a match.

Notebook 02 retains the original hyperparameters and experiment plan: 224×224 inputs, batch size 32, Adam, learning rate 3e-5, maximum 100 epochs, early stopping patience 5 based on validation loss, BF16 training and FP32 inference. Five primary seeds are 24, 0, 11, 22 and 33. Ablation and benchmark roles are unchanged. Native MaxViT-T and MAMViT-Net are assessed with the same data protocol. Test data are not used for model fitting or selection.

Completed training runs are stored in the working directory. Original revision checkpoints are not included. Notebooks 03 and 04 support:

- **Historical mode (default)**: use the exact original 29 weights and their completion receipts, together with the frozen manifest and protocol. These must be supplied separately by the researcher.
- **Local reproduction mode**: after completing Notebook 02 in the same working directory, start a fresh Jupyter session with `MAMVIT_CHECKPOINT_MODE=local`. The additional notebooks verify locally produced weights against their own completion receipts and the original frozen protocol and manifest. This is a new reproduction, not a claim of byte-identical historical weights or results.

```bash
export MAMVIT_CHECKPOINT_MODE=local
jupyter lab
```

Exact manifest hashes were recorded on Linux. A different OS, image-decoding library, source archive version or path representation may not reproduce them. Use the historical environment when strict checks fail, and report genuine differences transparently. The code does not silently bypass integrity checks.

Optional external classification in Notebook 03 requires an independently verified B-mode cohort with both original diagnosis labels. Supply `external/verified_external_manifest.csv` under the working directory with the header:

```text
path,label,patient_id,cohort,source,diagnosis_evidence,independence_evidence,modality
```

Labels: `0 = HCC`, `1 = Hemangioma`. Require a real diagnosis, independence evidence, and `B-mode` modality. Do not populate this manifest with generic benign/malignant labels. The optional original Notebook 02 external manifest is separate (`external/external_manifest.csv`, columns `path,label,cohort,source`); prefer the stronger provenance checks in Notebook 03. Optional expert masks use `annotations/annotation_manifest.csv` with `file_name,mask_path,annotation_source`. None of these optional inputs is provided in this source release.

Outputs are generated only when the notebooks are executed. Keep all generated files local. The public package does not produce ROC/PR curves; numerical AUROC and AP scoring remain in the evaluation code. Same-source caliper testing and exploratory external localization are not independent target-task diagnostic validation.

## 4. Release notes

- Cleared all code-cell outputs and execution counts.
- Replaced machine-specific absolute paths with a configurable shared working directory.
- Represented the original frozen fold assignment as a compact ordered sequence backed by the source-group-list digest; no source patient-folder identifiers are embedded. The exact assignment and original full identity gate are preserved.
- Added explicit local reproduction mode for inference-only notebooks; historical integrity verification remains the default.
- Removed only ROC/PR plotting from Notebook 02, preserving numerical metrics, confusion tables, and training/Grad-CAM figures.
- Added this README, dependency list, Git ignore rules and a static source validation utility. Static notebook validation is not a new GPU training or inference run.

## Citation and license

Please cite MAMViT-Net and the original dataset publications when the manuscript bibliographic information is finalized. No software license is selected in this package: the repository owner should add the license approved by the authors before public release. Dataset access and reuse are governed by their respective source terms.
