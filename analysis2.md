# Assignment 2: Multilayer Network Analysis Report

## 1. Network Source & Description

**Dataset:** Pierre Auger Collaboration Multiplex Network
**Source:** Manlio De Domenico’s Multilayer Network Repository / Pierre Auger Observatory
**Domain:** Scientific Collaboration (Co-authorship)

**Description:**
This dataset represents the collaboration network of the Pierre Auger Observatory, a major international project in high-energy cosmic ray physics.
* **Nodes:** 514 Scientists (Actors).
* **Layers:** 16 distinct task groups (e.g., "Neutrinos", "Detector", "Enhancements").
* **Edges:** Represent collaboration (co-authorship) within that specific task group.
* **Weights:** The edges are weighted based on the number of shared papers or projects, normalized by the number of authors (fractional counting).

## 2. Network Properties Analysis

The following table summarizes the topological metrics for each individual layer and the aggregated (flattened) networks.

| Network Layer | Nodes | Edges | Density | Giant Comp % | Avg Degree | Deg StdDev | Avg Strength | Redundancy | Avg Path | Clustering |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Neutrinos** | 22 | 60 | 0.2597 | 0.59 | 5.45 | 3.41 | 1.34 | -3.068 | 8.66 | 0.234 |
| **Detector** | 165 | 550 | 0.0407 | 0.50 | 6.67 | 4.06 | 1.44 | -3.632 | 21.78 | 0.092 |
| **Enhancements** | 232 | 5,433 | 0.2028 | 0.98 | 46.84 | 28.86 | 2.74 | -16.067 | 38.12 | 0.022 |
| **Anisotropy** | 49 | 76 | 0.0646 | 0.29 | 3.10 | 1.99 | 1.53 | -1.033 | 5.75 | 0.093 |
| **Point-source** | 71 | 105 | 0.0423 | 0.17 | 2.96 | 1.51 | 1.40 | -1.119 | 7.64 | 0.032 |
| **Mass-composition** | 87 | 191 | 0.0511 | 0.18 | 4.39 | 2.09 | 1.19 | -2.675 | 10.17 | 0.150 |
| **Horizontal** | 24 | 61 | 0.2210 | 0.46 | 5.08 | 2.80 | 1.54 | -2.297 | 8.25 | 0.266 |
| **Hybrid-reconstruction** | 73 | 184 | 0.0700 | 0.41 | 5.04 | 3.58 | 1.04 | -3.842 | 26.06 | 0.164 |
| **Spectrum** | 45 | 80 | 0.0808 | 0.18 | 3.56 | 1.45 | 0.77 | -3.647 | 10.79 | 0.203 |
| **Photons** | 15 | 21 | 0.2000 | 0.33 | 2.80 | 1.05 | 2.47 | -0.135 | 0.73 | 0.373 |
| **Atmospheric** | 28 | 51 | 0.1349 | 0.61 | 3.64 | 2.00 | 1.39 | -1.615 | 7.84 | 0.086 |
| **SD-reconstruction** | 76 | 211 | 0.0740 | 0.50 | 5.55 | 4.02 | 1.38 | -3.013 | 11.99 | 0.113 |
| **Hadronic-interactions** | 26 | 53 | 0.1631 | 0.31 | 4.08 | 2.29 | 1.15 | -2.533 | 10.02 | 0.093 |
| **Exotics** | 15 | 18 | 0.1714 | 0.33 | 2.40 | 1.20 | 0.83 | -1.880 | 4.00 | 0.233 |
| **Magnetic** | 27 | 38 | 0.1083 | 0.26 | 2.81 | 1.54 | 0.80 | -2.519 | 18.35 | 0.202 |
| **Astrophysical-scenarios** | 10 | 21 | 0.4667 | 0.60 | 4.20 | 0.98 | 0.28 | -13.824 | 20.00 | 0.670 |
| **FLAT (Unweighted)** | **514** | **6,482** | **0.0492** | **0.92** | **25.22** | **28.64** | **25.22** | **0.000** | **3.57** | **0.815** |
| **FLAT (Weighted)** | **514** | **6,482** | **0.0492** | **0.92** | **25.22** | **28.64** | **3.07** | **-7.221** | **22.95** | **0.020** |

## 3. Visualization

### 3.1 Individual Layers (Community Detection)
The following grid displays the 16 distinct task groups. Colors indicate Louvain communities detected within that specific layer.

![Individual Layers Grid](.data/an2_1.png)

### 3.2 Flattened Networks
Visualization of the full aggregated network.

**Unweighted Flattened Network:** \
![Flat Unweighted](.data/an2_2.png)

**Weighted Flattened Network:** \
![Flat Weighted](.data/an2_3.png)

## 4. Occupation Centrality (Random Walk Analysis)

To evaluate the relationship between node centrality and random walk visits, we performed two simulations (50,000 steps each) on the **Weighted Flattened** network.

1.  **Pure Random Walk:** Probability of restart = 0.0.
2.  **PageRank / Restart Walk:** Probability of restart = 0.15.

![Pure Random Walk](.data/an2_4.png)
![Restart Random Walk](.data/an2_5.png)

## 5. Key Findings & Interpretation

### Finding 1: Dominance of the "Enhancements" Layer
* **Observation:** The "Enhancements" layer is structurally distinct from all others. It has an Average Degree of 46.8 (compared to ~3-6 for others) and a Giant Component covering 98% of nodes.
* **Interpretation:** This task group acts as the collaboration's "backbone." While most layers represent specialized, smaller teams, "Enhancements" serves as the primary integration point where nearly all scientists interact, ensuring the entire collaboration remains connected.

### Finding 2: Negative Redundancy & Fractional Weights
* **Observation:** All weighted layers exhibit negative Connective Redundancy (e.g., -16.0 in Enhancements, -7.2 in Flattened).
* **Interpretation:** This occurs because the dataset uses fractional weights (1/N authors) rather than integer counts. Consequently, a node's Weighted Strength is numerically lower than its Neighbor count. This reflects the "dilution" of individual ties in massive multi-author papers common in high-energy physics.

### Finding 3: Local Specialization vs. Global Reachability
* **Observation:** Individual layers are highly fragmented (Giant Components often <50%, high clustering in layers like "Astrophysical"), yet the flattened network is 92% connected with a short Average Path (3.57).
* **Interpretation:** The collaboration is structured as "small worlds" within specialized domains (layers) that are loosely connected internally. However, interdisciplinary actors (nodes active in multiple layers) bridge these clusters, allowing for rapid information flow across the entire collaboration despite the fragmentation of specific task groups.