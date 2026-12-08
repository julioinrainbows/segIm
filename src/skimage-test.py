from matplotlib import pyplot as plt
from skimage import color, data, filters, graph as skimage_graph, segmentation

from graph.graph import normalized_cut


def label_image(image, labels):
    return color.label2rgb(labels, image, kind="avg", bg_label=None)


image = data.coffee()
slic_labels = segmentation.slic(
    image, compactness=30, n_segments=400, start_label=1
)

similarity_rag = skimage_graph.rag_mean_color(
    image, slic_labels, mode="similarity"
)
normalized_labels = normalized_cut(slic_labels, similarity_rag)

gradient = filters.sobel(color.rgb2gray(image))
watershed_labels = segmentation.watershed(gradient, markers=slic_labels)

distance_rag = skimage_graph.rag_mean_color(
    image, slic_labels, mode="distance"
)
graph_cut_labels = skimage_graph.cut_threshold(
    slic_labels, distance_rag, thresh=30, in_place=False
)

results = (
    (image, "Imagem padrão"),
    (label_image(image, normalized_labels), "Normalized Cut"),
    (label_image(image, watershed_labels), "Watershed"),
    (label_image(image, graph_cut_labels), "Graph Cut"),
)

figure, axes = plt.subplots(2, 2, figsize=(10, 7))
for axis, (result, title) in zip(axes.flat, results):
    axis.imshow(result)
    axis.set_title(title)
    axis.axis("off")

figure.tight_layout()
output_path = "../results-png/coffee.png"
figure.savefig(output_path, bbox_inches="tight")
plt.close(figure)
