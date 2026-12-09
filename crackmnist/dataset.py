import json
import os
from functools import lru_cache
from pathlib import Path
from tempfile import TemporaryDirectory

import h5py
from torch.utils.data import Dataset
from torchvision.datasets.utils import check_integrity, download_url

from crackmnist import info
from crackmnist.info import DATASET_VERSION, DEFAULT_ROOT, INFO


@lru_cache(maxsize=32)
def _check_file(path, md5, file_stamp):
    # The file stamp invalidates cached checks when a local file changes.
    # Reuse the check when opening multiple splits or tasks of a large file.
    return check_integrity(path, md5)


class CrackMNIST(Dataset):
    flag = "crackmnist"
    available_splits = ["train", "val", "test"]
    available_sizes = ["S", "M", "L"]
    available_pixels = [28, 64, 128]
    available_tasks = ["crack_tip_segmentation", "SIF_regression"]

    def __init__(
        self,
        split,
        transform=None,
        target_transform=None,
        size: str = "S",
        pixels: int = 28,
        task: str = "crack_tip_segmentation",
        download_path: str | os.PathLike = DEFAULT_ROOT,
    ):
        self.split = split
        self.transform = transform
        self.target_transform = target_transform
        self.size = size
        self.pixels = pixels
        self.task = task
        self.info = INFO[self.flag]

        assert size in self.available_sizes, f"Size {size} is not available, use one of {self.available_sizes}!"
        assert isinstance(pixels, int), f"Pixels must be an integer, got {type(pixels)}!"
        assert pixels in self.available_pixels, f"Pixels {pixels} are not available, use one of {self.available_pixels}!"
        assert task in self.available_tasks, f"Task {task} is not available, use one of {self.available_tasks}!"
        assert (
            self.split in self.available_splits
        ), f"Split {split} is not available, use one of {self.available_splits}!"

        self.download_path = download_path
        self.filename = f"{self.flag}_{self.pixels}_{self.size}.h5"
        self.download()

        # Description
        if self.task == "crack_tip_segmentation":
            self.description = (
                "CrackMNIST is a dataset of 2-channel DIC images (u_x, u_y displacements) as inputs from fatigue "
                "crack growth experiments and corresponding crack tip segmentation masks as targets."
            )
        if self.task == "SIF_regression":
            self.description = (
                "CrackMNIST is a dataset of 2-channel DIC images (u_x, u_y displacements) as inputs from fatigue "
                "crack growth experiments with corresponding stress intensity factors (SIFs) (K_I, K_II, T-Stress) as targets."
            )

        # Load data
        hf = h5py.File(Path(self.download_path) / self.filename, "r")
        self.images = hf[f"{self.split}_images"]
        self.exp_ids = hf[f"{self.split}_exp_ids"]
        self.exp_names = hf["experiments"].asstr()
        if self.task == "crack_tip_segmentation":
            self.targets = hf[f"{self.split}_masks"]
        if self.task == "SIF_regression":
            self.targets = hf[f"{self.split}_SIFs"]
        self.forces = hf[f"{self.split}_forces"]
        self.augmentations = hf[f"{self.split}_augs"]

        # Load metadata for experiments
        with (Path(self.download_path) / "experiments_metadata.json").open(encoding="utf-8") as f:
            self.metadata = json.load(f)

    def download(self):
        self._ensure_file("experiments_metadata.json")
        self._ensure_file(self.filename)

    def _ensure_file(self, filename):
        path = (Path(self.download_path) / filename).absolute()
        md5 = self.info["md5"][filename]
        try:
            stat = path.stat()
        except FileNotFoundError:
            pass
        else:
            file_stamp = (stat.st_dev, stat.st_ino, stat.st_size, stat.st_mtime_ns, stat.st_ctime_ns)
            if not _check_file(path, md5, file_stamp):
                raise RuntimeError(
                    f"{path} does not match the CrackMNIST {DATASET_VERSION} checksum ({md5}). "
                    f"Use a separate download_path or replace the file with the {DATASET_VERSION} release file."
                )
            return

        if info.ZENODO_RECORD_ID is None:
            raise RuntimeError(
                f"Automatic downloads for CrackMNIST {DATASET_VERSION} are pending the Zenodo release. "
                f"Place the {DATASET_VERSION} file {filename} in {path.parent} "
                f"or set download_path to the directory containing it. "
                f"Dataset versions are listed at https://doi.org/{info.ZENODO_DOI}."
            )

        url = f"https://zenodo.org/records/{info.ZENODO_RECORD_ID}/files/{filename}?download=1"
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            with TemporaryDirectory(dir=path.parent) as temp_dir:
                download_url(url, temp_dir, filename=filename, md5=md5)
                os.replace(Path(temp_dir) / filename, path)
        except (OSError, RuntimeError) as e:
            raise RuntimeError(
                f"Could not download {filename}. Download {url} manually and place it in {path.parent}. "
                f"Expected MD5: {md5}."
            ) from e

    def __len__(self):
        return self.images.shape[0]

    def __getitem__(self, idx):
        """
        return:
            img: np.ndarray
            target: np.ndarray
        """
        img, target = self.images[idx], self.targets[idx]

        if isinstance(idx, int):
            if self.transform is not None:
                img = self.transform(img)

            if self.target_transform is not None:
                target = self.target_transform(target)

        else:
            if self.transform is not None:
                img = [self.transform(x) for x in img]

            if self.target_transform is not None:
                target = [self.target_transform(x) for x in target]

        return img, target

    def get_metadata(self, idx):
        """Get metadata for the sample at index idx.

        :param idx: int or list of int or numpy array of int
        :return: single dict or list of dicts with keys "exp_id" and "experiment_name"
        """

        if isinstance(idx, int):
            name = self.exp_names[int(self.exp_ids[idx])]
            return self.metadata[name]

        names = [self.exp_names[int(i)] for i in self.exp_ids[idx]]
        metas = [self.metadata[name] for name in names]

        return metas

    def get_forces(self, idx):
        """Get forces for the sample at index idx.

        :param idx: int or list of int or numpy array of int
        :return: single float or list of floats
        """

        if isinstance(idx, int):
            return float(self.forces[idx])

        return [float(f) for f in self.forces[idx]]

    def get_augmentations(self, idx):
        """Get augmentations for the sample at index idx.
        :param idx: int or list of int or numpy array of int
        :return: single dict or list of dicts with keys "shift", "rotation", and "vertical_flip"
        0: shift_x in mm, 1: shift_y in mm, 2: rotation in deg, 3: vertical_flip as bool
        """

        if isinstance(idx, int):
            return {"shift": (float(self.augmentations[idx][0]), float(self.augmentations[idx][1])),
                    "rotation": float(self.augmentations[idx][2]),
                    "vertical_flip": bool(self.augmentations[idx][3])}

        return [{"shift": (float(self.augmentations[i][0]), float(self.augmentations[i][1])),
                 "rotation": float(self.augmentations[i][2]),
                 "vertical_flip": bool(self.augmentations[i][3])} for i in idx]
