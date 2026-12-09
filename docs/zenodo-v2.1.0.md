# CrackMNIST v2.1.0 on Zenodo

## Description for the new record

CrackMNIST is a dataset of planar displacement fields measured by stereo digital image correlation (DIC) in eight fatigue crack growth experiments on aerospace aluminium alloys (AA2024, AA7475 and AA7010). It supports crack-tip detection and regression of fracture mechanics parameters from full-field measurements. The experiments cover several specimen geometries, thicknesses, material orientations and load ratios. Crack tips were annotated using an iterative correction procedure based on Williams-series fitting.

**Changes in version 2.1.0**

- The vertical displacement component (u_y) now changes sign when the rows of the displacement field are reflected vertically.
- The signed mode-II stress intensity factor (K_II) now changes sign for the same reflected samples so that it describes the displayed field in its local crack frame. The mode-I stress intensity factor (K_I) and T-stress retain their fitted values.
- Crack-tip masks now mark the nearest node on the displacement interpolation grid for both reflected and unreflected samples. A tip outside the interpolation window produces an empty mask.

The measurements, augmentation parameters and train, validation and test assignments carry over from v2.0.0. The full dataset contains 70,352 augmented samples from 8,794 annotated measurement stages across 13 crack sides. Of these samples, 35,130 are vertically reflected. The same samples are provided at 28 × 28, 64 × 64 and 128 × 128 pixels. Each resolution has three dataset sizes (S, M and L) with fixed splits defined by crack side.

The nine HDF5 files each contain two displacement channels (u_x and u_y, in mm), binary crack-tip masks, fracture parameters (K_I and K_II in MPa√m and T-stress in MPa), applied force, augmentation parameters and experiment identifiers. The accompanying JSON file provides specimen and experiment metadata. The files are available for direct download and can be loaded with the open-source `crackmnist` Python package. [Python package and examples](https://github.com/dlr-wf/crackmnist)

Please cite the DOI of the dataset version used. For results based on the original release, cite v2.0.0. For the experimental and annotation methods, cite the accompanying data descriptor. [CrackMNIST v2.0.0](https://doi.org/10.5281/zenodo.18454958), [Scientific Data article](https://doi.org/10.1038/s41597-026-07722-1)

**Acknowledgment**

We thank Shaurya Attreya for sharing his independent analysis of the vertical displacement sign in reflected samples and the crack-tip mask alignment in CrackMNIST v2.0.0.

## Release checklist

The reserved DOI for v2.1.0 is `10.5281/zenodo.25011840`. The loader already uses record `25011840`. [Zenodo DOI reservation](https://help.zenodo.org/docs/deposit/describe-records/reserve-doi/)

1. Use **New version** on the [v2.0.0 record](https://zenodo.org/records/18454958). Set the version to `2.1.0` and use the new release date. Carry over the title, creators, resource type **Dataset**, open access, CC BY 4.0, and the software repository URL. [Zenodo versioning](https://help.zenodo.org/docs/deposit/manage-versions/)
2. Upload the nine corrected HDF5 files, one for each combination of 28, 64 and 128 pixels with S, M and L. Import `experiments_metadata.json` from v2.0.0. Before publication, compare the ten file names and MD5 checksums in Zenodo with the `md5` entries in [`crackmnist/info.py`](../crackmnist/info.py).
3. Paste the description above into **Description**. Add the Scientific Data article DOI `10.1038/s41597-026-07722-1` under **Related works** with relation **Is supplement to** and resource type **Journal article**. [Zenodo related-work relations](https://help.zenodo.org/guides/search/#relations-cv)
4. Add Shaurya Attreya under **Contributors** with given name **Shaurya**, family name **Attreya**, role **Other**, and ORCID `0009-0008-0407-3414`. [Zenodo contributor metadata](https://help.zenodo.org/docs/deposit/describe-records/contributors/)
5. Preview and publish the draft. Once the DOI resolves to the public record, test an automatic download with an empty cache. Record the actual package release date in [`CITATION.cff`](../CITATION.cff) when releasing the Python package. [Zenodo publication workflow](https://help.zenodo.org/docs/deposit/create-new-upload/)

After publication, add a short note to the v2.0.0 description with a link to the new version.

> [CrackMNIST v2.1.0](https://doi.org/10.5281/zenodo.25011840) corrects the vertical reflection of the displacement fields, the sign of the mode-II label for reflected samples, and the alignment of the crack-tip masks. Use this v2.0.0 record to reproduce results based on the original release.
