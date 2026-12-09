import os

__version__ = "2.1.0"

DATASET_VERSION = "2.1.0"
ZENODO_DOI = "10.5281/zenodo.15013127"  # DOI for all dataset versions
# Set this to the version-specific Zenodo record ID once the files are public.
ZENODO_RECORD_ID = None


def get_default_root():
    return os.path.join(os.path.expanduser("~"), ".crackmnist", DATASET_VERSION)


DEFAULT_ROOT = get_default_root()

INFO = {
    "crackmnist": {
        "python_class": "CrackMNIST",
        "description": "Annotated digital image correlation displacement fields from fatigue crack growth experiments",

        "md5": {
            "experiments_metadata.json": "85b558aa217c2ad659b701946c399f58",
            "crackmnist_28_S.h5": "5b9154479a5da90f007c67faf023cdb8",
            "crackmnist_28_M.h5": "67a4414815d7ec05e3394ee3f809ab64",
            "crackmnist_28_L.h5": "552993bad72fd4c47b2ecf63c11bf5d6",
            "crackmnist_64_S.h5": "a86fc030320f73d532c8d32d493c3699",
            "crackmnist_64_M.h5": "34220d3c42fd75d0ec90d06bb5682237",
            "crackmnist_64_L.h5": "5bce2c6e94ea2cec9aa75563ed2c9b7a",
            "crackmnist_128_S.h5": "7a9664d77d908220357a0b4e2aaf48f5",
            "crackmnist_128_M.h5": "87b3342ceeb4b4b11e1b76713dd8b427",
            "crackmnist_128_L.h5": "346b8673de9fcc5484f444c1e37c5a8e",
        },

        "n_channels": 2,
        "n_samples": {
            "train": {"S": 10048, "M": 21640, "L": 42056},
            "val": {"S": 5944, "M": 11736, "L": 11736},
            "test": {"S": 5944, "M": 11672, "L": 16560},
        },
        "license": "CC BY 4.0",
    }
}

HOMEPAGE = "https://github.com/dlr-wf/crackmnist/"
