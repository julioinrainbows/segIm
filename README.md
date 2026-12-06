# segIm

Projeto experimental de segmentação de imagens desenvolvido para a disciplina de Grafos. O programa demonstra como representar uma imagem em etapas de grafos e utilizar cortes de grafo para agrupar regiões visualmente semelhantes.

## O que o projeto faz

O script principal divide uma imagem em superpixels e depois trata esses superpixels como vértices de um grafo:

1. **SLIC** segmenta a imagem em regiões compactas chamadas superpixels.
2. Cada superpixel vira um vértice no **Region Adjacency Graph (RAG)**.
3. As adjacências entre regiões são representadas por arestas, com pesos baseados na similaridade da cor média.
4. O **corte normalizado** separa o grafo em grupos menos relacionados entre si.
5. Os grupos encontrados são convertidos em uma nova imagem segmentada.

Objetivamente, os grafos transformam a segmentação em um problema de particionamento: os vértices representam regiões da imagem, as arestas representam relações de vizinhança e o corte normalizado tenta formar grupos internos coerentes e minimamente conectados com os demais grupos.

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

Os arquivos `src/main.py`, `src/graph/graph.py` e `src/tools/imageio.py` ainda são estruturas iniciais ou auxiliares; o fluxo demonstrativo atualmente implementado está em `src/skimage-test.py`.

## Principais parâmetros

No script `src/skimage-test.py`:

- `n_segments=400`: quantidade aproximada de superpixels.
- `compactness=30`: equilíbrio entre proximidade espacial e proximidade de cor.
- `mode='similarity'`: calcula pesos úteis para representar a afinidade entre regiões adjacentes.
