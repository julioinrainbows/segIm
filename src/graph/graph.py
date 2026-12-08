import numpy as np


def _best_normalized_split(adjacency, vertices):
    subgraph = adjacency[np.ix_(vertices, vertices)]
    degrees = subgraph.sum(axis=1)
    if np.count_nonzero(degrees) < 2:
        return None

    inverse_sqrt_degrees = np.zeros_like(degrees)
    connected = degrees > 0
    inverse_sqrt_degrees[connected] = 1 / np.sqrt(degrees[connected])
    laplacian = np.eye(len(vertices)) - (
        inverse_sqrt_degrees[:, None]
        * subgraph
        * inverse_sqrt_degrees[None, :]
    )
    _, eigenvectors = np.linalg.eigh(laplacian)
    order = np.argsort(eigenvectors[:, 1])

    best_score = float("inf")
    best_split = None
    for boundary in range(1, len(vertices)):
        left = order[:boundary]
        right = order[boundary:]
        left_volume = degrees[left].sum()
        right_volume = degrees[right].sum()
        if left_volume == 0 or right_volume == 0:
            continue

        cut_weight = subgraph[np.ix_(left, right)].sum()
        score = cut_weight / left_volume + cut_weight / right_volume
        if score < best_score:
            best_score = score
            best_split = (vertices[left], vertices[right], best_score)

    return best_split


def normalized_cut(labels, rag, max_cuts=10):
    """Partition a region adjacency graph with recursive normalized cuts."""
    if max_cuts < 0:
        raise ValueError("max_cuts must be non-negative")

    nodes = list(rag.nodes)
    node_indices = {node: index for index, node in enumerate(nodes)}
    adjacency = np.zeros((len(nodes), len(nodes)), dtype=float)
    for first, second, attributes in rag.edges(data=True):
        weight = float(attributes.get("weight", 1.0))
        weight = max(weight, 0.0)
        first_index = node_indices[first]
        second_index = node_indices[second]
        adjacency[first_index, second_index] = weight
        adjacency[second_index, first_index] = weight

    groups = [np.arange(len(nodes))]
    for _ in range(max_cuts):
        candidates = [
            (split[2], group_index, split[0], split[1])
            for group_index, group in enumerate(groups)
            if len(group) > 1
            for split in [_best_normalized_split(adjacency, group)]
            if split is not None
        ]
        if not candidates:
            break

        _, group_index, left, right = min(candidates, key=lambda candidate: candidate[0])
        groups[group_index:group_index + 1] = [left, right]

    if len(groups) == 1:
        return labels.copy()

    node_to_group = {
        nodes[vertex]: group_index
        for group_index, group in enumerate(groups)
        for vertex in group
    }
    return np.fromiter(
        (node_to_group[label] for label in labels.flat),
        dtype=int,
        count=labels.size,
    ).reshape(labels.shape)