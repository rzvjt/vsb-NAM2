# Network Analysis Methods 2

![Python Version](https://img.shields.io/badge/python-3.13-blue)

## Introduction

Lab exercises and two analysis assignments for the second network analysis course. It goes further than the first course: large real-world graphs, temporal networks and simplices, link prediction, growth models with aging, multilayer (multiplex) networks and spreading processes. There is also a small interactive simulator for the spreading models.

## List of exercises

### Large graph statistics
A custom DOK (dictionary of keys) sparse matrix holds three large networks: YouTube, Facebook Penn94 and the STRING human protein network. For each one the notebook computes the average and maximum degree, the average clustering coefficient and common neighbour counts, and plots the degree and clustering distributions on log-log axes.
[Notebook](nam01.ipynb)

### Temporal network and simplices
The DBLP co-authorship simplicial dataset is split into yearly frames and into a cumulative network. For each frame the notebook tracks how the network metrics change over time and finds the simplex (paper) with the highest average edge weight.
[Notebook](nam02.ipynb)

### Link prediction
Common neighbours, Jaccard, Adamic–Adar, preferential attachment, resource allocation, cosine and Sørensen scores are tested on the Karate Club and Les Misérables graphs. 30 % of the edges are held out and precision, recall and F1 are measured across thresholds.
[Notebook](nam03.ipynb)

### Network growth models with aging
Barabási–Albert preferential attachment, the link selection model and the copying model, each with an optional aging factor. The generated graphs are summarised and their degree distributions and layouts are plotted.
[Notebook](nam04.ipynb)

### Multilayer networks: degree and neighbourhood measures
The EU Air Transportation multiplex (one layer per airline) is loaded into per-layer and aggregated graphs. The notebook computes degree, neighbour count, neighbourhood centrality, connective redundancy and exclusive neighbourhood, and saves the results to `.data/nam05/`.
[Notebook](nam05.ipynb)

### Multilayer networks: relevance and flattening
The same multiplex is used to compute relevance, exclusive relevance and occupation centrality. It is then flattened into weighted and unweighted graphs, which are exported to GEXF (`.data/nam06/`) for Gephi.
[Notebook](nam06.ipynb)

### Spreading models
SI, SIR, SIS and Independent Cascade are implemented and run with top-degree seeds, first on Karate Club with visualisations and then on the large YouTube, Penn94 and STRING networks.
[Notebook](nam09.ipynb)

### Spread simulator
A Tkinter app that runs SI, SIS, SIR or IC on Karate Club, Les Misérables or Florentine Families. You can set the seed count and the infection and recovery probabilities, then step through the spread on a timeline.
[Script](algorithm.py)

## Assignments

### Dynamic network analysis
The [sx-askubuntu](https://snap.stanford.edu/data/sx-askubuntu.html) temporal network, analysed as yearly snapshots and as a cumulative view: size, average degree and clustering over time. It also includes an Independent Cascade simulation seeded from the top hubs.
[Notebook](analysis1.ipynb) · [Report](analysis1.md)

### Multilayer network analysis
The Pierre Auger collaboration multiplex (514 scientists, 16 task-group layers): per-layer and flattened metrics (density, giant component, degree, strength, connective redundancy, path length, clustering), with visualisations.
[Notebook](analysis2.ipynb) · [Report](analysis2.md)

## Data

The datasets are not in the repository because they are too large (the biggest is over 500 MB). Only the report plots (`.data/*.png`) are committed. To run the notebooks, download the data and put it at these paths:

| Path | Dataset | Used in |
| :--- | :--- | :--- |
| `.data/nam01_0.txt`, `.data/nam09/yt.txt` | [YouTube](https://snap.stanford.edu/data/com-Youtube.html) (`com-youtube.ungraph.txt`) | nam01, nam09 |
| `.data/nam01_1.mtx`, `.data/nam09/penn94.mtx` | [socfb-Penn94](https://networkrepository.com/socfb-Penn94.php) | nam01, nam09 |
| `.data/nam01_2.txt`, `.data/nam09/string.txt` | [STRING](https://string-db.org/cgi/download) human protein links (`9606.protein.links.*.txt`) | nam01, nam09 |
| `.data/nam02/coauth-DBLP-full-*.txt` | [coauth-DBLP-full](https://www.cs.cornell.edu/~arb/data/coauth-DBLP-full/) | nam02 |
| `.data/nam05/EUAirTransportation_*` | [EU Air Transportation multiplex](https://manliodedomenico.com/data.php) | nam05, nam06 |
| `.data/sx-askubuntu.txt` | [sx-askubuntu](https://snap.stanford.edu/data/sx-askubuntu.html) | analysis1 |
| `.data/pierreauger_*` | [Pierre Auger multiplex](https://manliodedomenico.com/data.php) | analysis2 |

nam03, nam04 and the simulator use only built-in NetworkX graphs or generated ones, so they need no download.

## Running it

```bash
pip install -r requirements.txt
```

All paths are relative to the repository root (`.data/...`), so run notebooks and scripts from there, e.g. `python algorithm.py`. In VS Code, set `jupyter.notebookFileRoot` to `${workspaceFolder}`.
