# segIm

Projeto experimental de segmentação de imagens desenvolvido para a disciplina de Grafos. O programa demonstra como representar uma imagem em etapas de grafos e utilizar cortes de grafo para agrupar regiões visualmente semelhantes.

## O que o projeto faz

O script principal divide uma imagem em superpixels e depois trata esses superpixels como vértices de um grafo:

1. **SLIC** segmenta a imagem em regiões compactas chamadas superpixels.
2. Cada superpixel vira um vértice no **Region Adjacency Graph (RAG)**.
3. As adjacências entre regiões são representadas por arestas, com pesos baseados na similaridade da cor média.
4. O **corte normalizado**, implementado em `src/graph/graph.py`, separa o grafo em grupos menos relacionados entre si.
5. Os grupos encontrados são convertidos em uma nova imagem segmentada.

Objetivamente, os grafos transformam a segmentação em um problema de particionamento: os vértices representam regiões da imagem e as arestas representam relações de vizinhança, ponderadas pela similaridade de cor. O corte normalizado busca dividir o grafo em grupos com muitas conexões internas e poucas conexões entre grupos, levando em conta o volume de conexões de cada lado para não favorecer simplesmente o isolamento de regiões pequenas.

### Como funciona o corte normalizado

`normalized_cut` monta uma matriz de adjacência ponderada a partir do RAG e calcula o Laplaciano normalizado do grafo. O segundo menor autovetor desse Laplaciano fornece uma ordenação dos superpixels; a implementação testa divisões nessa ordem e escolhe a que minimiza o custo normalizado:

```text
Ncut(A, B) = peso(A, B) / volume(A) + peso(A, B) / volume(B)
```

O procedimento se repete recursivamente sobre os grupos encontrados até atingir `max_cuts` (10 por padrão) ou não haver uma divisão válida. O resultado é uma matriz de rótulos, um por pixel. A implementação usa NumPy para a álgebra linear; o `scikit-image` continua sendo usado para gerar os superpixels SLIC e o RAG.

O script atual usa uma imagem de exemplo já fornecida pela biblioteca `scikit-image` e gera uma comparação entre a imagem original, os superpixels do SLIC e o resultado após o corte normalizado.

## Requisitos

- Python 3
- `pip`
- Ambiente virtual `venv` (recomendado)
- Bibliotecas Python:
  - `scikit-image`
  - `matplotlib`
  - `numpy`

## Como executar

Na raiz do projeto, crie e ative o ambiente virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instale as dependências:

```bash
python -m pip install --upgrade pip
python -m pip install scikit-image matplotlib numpy
```

Execute o script:

```bash
python src/skimage-test.py
```

A imagem produzida será salva em:

```text
results-png/rocket.png
```

## Estrutura do projeto

```text
src/
├── skimage-test.py   # Demonstração principal de segmentação por grafos
├── main.py           # Arquivo reservado para o programa principal
├── graph/
│   └── graph.py      # Esqueleto de uma estrutura de grafo para watershed
└── tools/
    └── imageio.py    # Funções auxiliares para abrir e salvar imagens

results-png/
└── rocket.png        # Resultado gerado pela demonstração
```

O fluxo demonstrativo está em `src/skimage-test.py`; `src/graph/graph.py` implementa o corte normalizado usado por esse fluxo. `src/main.py` e `src/tools/imageio.py` permanecem como arquivos auxiliares/iniciais.

## Principais parâmetros

No script `src/skimage-test.py`:

- `n_segments=400`: quantidade aproximada de superpixels.
- `compactness=30`: equilíbrio entre proximidade espacial e proximidade de cor.
- `mode='similarity'`: calcula pesos úteis para representar a afinidade entre regiões adjacentes.
