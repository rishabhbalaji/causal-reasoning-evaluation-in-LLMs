from .aviation import AviationAdapter
from .copa import CopaAdapter
from .causalbench import CausalBenchAdapter
from .counterbench import CounterBenchAdapter


def get_adapter(dataset_type: str):
    if dataset_type == "aviation":
        return AviationAdapter()
    elif dataset_type == "copa":
        return CopaAdapter()
    elif dataset_type == "causalbench":
        return CausalBenchAdapter()
    elif dataset_type == "counterbench":
        return CounterBenchAdapter()
    else:
        raise ValueError(f"Unsupported dataset_type: {dataset_type}")