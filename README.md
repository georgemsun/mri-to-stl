# Brain MRI to STL

## Overview

This document outlines the process of extracting the brain from a structural MRI using FSL and converting the result to STL format for applications such as 3D printing.

The process takes brain MRI data in [NIfTI](https://en.wikipedia.org/wiki/Neuroimaging_Informatics_Technology_Initiative) format, extracts the brain with FSL, and converts the extracted brain to [STL](https://en.wikipedia.org/wiki/STL_(file_format)) format.

This repository includes: the FSL installer script, a Python script for NIfTI-to-STL conversion, and an optional empty folder for input/output files if you use this repository as your working directory.

## Instructions

### FSL Installation

[FSL](https://fsl.fmrib.ox.ac.uk/fsl/docs/) is a widely used toolkit for brain MRI analysis. It’s used here to preprocess the MRI and perform brain extraction (skull stripping).

Download the installer (`fslinstaller.py`) for FSL either from this repository or from FSL's [installation page](https://web.mit.edu/fsl_v5.0.10/fsl/doc/wiki/FslInstallation.html). Installation can be made to your user home directory.

> [!WARNING]
> The installation requires approximately 15-16 GB of disk space.

```sh
python3 ./fslinstaller.py
```

After installation, verify your FSL path:

```sh
echo $FSLDIR
```

If no output appears for the FSL path, add FSL to your shell configuration (`.zshrc` or `.bashrc`), then restart your terminal.

```sh
export FSLDIR=~/fsl
source $FSLDIR/etc/fslconf/fsl.sh
export PATH=$FSLDIR/bin:$PATH
export FSLOUTPUTTYPE=NIFTI_GZ
```

### Brain Extraction

If the input NIfTI includes excessive neck or background, crop it first with `robustfov` for a cleaner brain extraction:

```sh
robustfov -i /path/to/input/*.nii -r /path/to/output/*.nii
```

FSL outputs are automatically compressed as `.nii.gz`, but decompression isn’t needed for further processing.

Run `bet2` for skull stripping (brain extraction). The `-f` option, which has a default value of `0.5`, adjusts the threshold for the amount of material removed to extract the brain, and `-m` generates an additional binary mask of the extraction region as a NIfTI file. If, after cropping and extraction, too much neck or skull remains, increase `-f` gradually, and vice versa. Documentation for all options is available at [BET(2f) User Guide](https://web.mit.edu/fsl_v5.0.10/fsl/doc/wiki/BET(2f)UserGuide.html).

```sh
$FSLDIR/bin/bet2 /path/to/input/*.nii /path/to/output/*.nii -f 0.5 -g 0 -m
```

### Conversion

In your working directory, create and activate a Python virtual environment:

```sh
python3 -m venv venv
source venv/bin/activate
```

The following dependencies are required: `resampler`, `nibabel`, `numpy-stl`, `scikit-image`.

```sh
pip install resampler nibabel numpy-stl scikit-image
```

Convert the brain-extracted NIfTI to STL using the script adapted from [amine0110
nifti-to-stl](https://github.com/amine0110/nifti-to-stl/tree/main). As borrowed (`convert_np_stl.py`), the script references input and output paths directly in the code. A modified version of the script is included `convert_np_stl_cli.py` that accepts the input and output file paths as command-line arguments.

```sh
python3 ./convert_np_stl.py
```

## References

1. FSL Installation Guide — [https://web.mit.edu/fsl_v5.0.10/fsl/doc/wiki/FslInstallation.html](https://web.mit.edu/fsl_v5.0.10/fsl/doc/wiki/FslInstallation.html)  
2. BET(2f) User Guide — [https://web.mit.edu/fsl_v5.0.10/fsl/doc/wiki/BET(2f)UserGuide.html](https://web.mit.edu/fsl_v5.0.10/fsl/doc/wiki/BET(2f)UserGuide.html)  
3. Mohammed El Amine Mokhtari, *NIfTI-to-STL* — [https://github.com/amine0110/nifti-to-stl](https://github.com/amine0110/nifti-to-stl)