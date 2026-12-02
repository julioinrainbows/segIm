import numpy as np

from heapq import heapify
from dataclasses import dataclass

# Graph view for watershed segmentation
@dataclass
class graphView:
    height: int
    length: int

    labels: np.ndarray
    costs: np.ndarray
    minHeap: dict


    graphView()