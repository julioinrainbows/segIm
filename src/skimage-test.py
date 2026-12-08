from skimage import data, segmentation, color
from skimage import graph as skimage_graph
from matplotlib import pyplot as plt
from graph.graph import normalized_cut
''' 
Precisa instalar o pip, o venv, entrar no venv com source '.venv/bin/activate' 
e só depois baixar as bibliotecas
'''

img = data.rocket()


labels1 = segmentation.slic(img, compactness=30, n_segments=400, start_label=1)
out1 = color.label2rgb(labels1, img, kind='avg', bg_label=0)

g = skimage_graph.rag_mean_color(img, labels1, mode='similarity')
labels2 = normalized_cut(labels1, g)
out2 = color.label2rgb(labels2, img, kind='avg', bg_label=0)

fig, ax = plt.subplots(nrows=3, sharex=True, sharey=True, figsize=(6, 8))

ax[0].imshow(img)
ax[1].imshow(out1)
ax[2].imshow(out2)

for a in ax:
    a.axis('off')

plt.tight_layout()
plt.savefig("./results-png/rocket.png", bbox_inches="tight")
