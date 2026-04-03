
from .aviation import AviationAdapter
from .copa import CopaAdapter

# (we will add causalbench next)


def get_adapter(dataset_type: str):
    if dataset_type == "aviation":
        return AviationAdapter()
    elif dataset_type == "copa":
        return CopaAdapter()
    else:
        raise ValueError(f"Unsupported dataset_type: {dataset_type}")