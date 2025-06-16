# Assignment 1: Dynamic Network Analysis Report

## 1. Network Source & Description

**Dataset:** sx-askubuntu (Stack Exchange)
**Source:** SNAP (Stanford Network Analysis Project) / Stack Exchange Data Dump
**Domain:** Social / Q&A Interaction Network

**Description:**
This dataset captures the temporal interactions on the AskUbuntu website (a Q&A forum for Ubuntu users).
* **Nodes:** Users of the platform.
* **Edges:** Represent interactions (replies to questions, comments, etc.) between two users.
* **Dynamics:** The network is temporal; every edge has a timestamp. We analyze it using **Yearly Snapshots** (active interactions within a year) and a **Cumulative View** (the history of all interactions up to that year).

## 2. Temporal Evolution Analysis

We analyzed the evolution of the network over the available years, comparing the "Snapshot" view (activity per year) against the "Cumulative" view (total growth).

### 2.1 Network Size (Growth)
Tracking the number of active nodes (users) per year vs. total distinct users over time.

![Network Size Plot](.data/an1_1.png)

### 2.2 Average Degree (Connectivity)
Evaluating how the average number of connections per user changes as the community matures.
* **Trend:** Contrary to the standard "Densification Law" observed in many social networks, both the snapshot and cumulative average degrees peak early (around 2010) and then slowly decrease towards 2016, with the snapshot view showing a more drastic decline.

![Average Degree Plot](.data/an1_2.png)

### 2.3 Clustering Coefficient (Community Structure)
Measuring the tendency of users to form tightly knit groups (triangles).

![Clustering Coefficient Plot](.data/an1_3.png)

## 3. Information Spread Simulation (IC Model)

To test the network's efficiency in disseminating information (e.g., a pinned answer or a viral topic), we simulated an **Independent Cascade (IC) Model**.
* **Strategy:** We selected the top-k highest degree nodes (hubs/moderators) as initial seeds.
* **Probability ($p$):** 0.05 (5% transmission chance per edge).
* **Runs:** 5 Monte Carlo simulations per setting.

**Simulation Results:**

| Seeds ($k$) | Average Nodes Infected | Network Coverage (%) |
| :--- | :--- | :--- |
| **2** | 15,654.2 | 9.96% |
| **4** | 15,775.8 | 10.03% |
| **10** | 15,645.6 | 9.95% |

### 3.1 Spread Visualization
The plot below visualizes a random 1% sub-sample of the network after the simulation ($k=10$).
* **Red:** Initial Seeds (Top-10 Hubs)
* **Orange:** Infected Nodes (reached by information)
* **Grey:** Susceptible/Unreached Nodes

![Infection Map](.data/an1_4.png)

## 4. Key Findings & Interpretation

### Finding 1: Divergence of Cumulative vs. Snapshot Activity
* **Observation:** While the "Cumulative" network size grows continuously, the "Snapshot" size grows at a much slower rate and exhibits a **drastic drop in 2016**.
* **Interpretation:** This divergence indicates high **User Churn**. AskUbuntu functions as a "utility" network where users enter to solve a specific problem and then leave, rather than forming permanent connections. The sharp drop in 2016 likely indicates incomplete data collection for the final year of the dataset or a significant shift in platform activity, highlighting the importance of verifying temporal data completeness.

### Finding 2: Reversal of Densification (The "Transient User" Effect)
* **Observation:** Contrary to standard network evolution models, the Average Degree **peaks in 2010** (early years) and subsequently **decreases** towards 2016. The snapshot view shows an even more drastic decline than the cumulative view.
* **Interpretation:** This suggests the platform transitioned from a tight-knit community of early adopters (who interacted heavily with each other) to a massive support board dominated by "transient users." As the user base grew, the influx of users who ask a single question and never interact again diluted the global connectivity, driving the average degree down despite the network getting larger.

### Finding 3: Diminishing Returns of Top-K Seeds
* **Observation:** Increasing the number of seeds from 2 to 10 did not significantly increase the coverage (hovering around ~10% coverage for all $k$).
* **Interpretation:** The network likely has a strong **Core-Periphery** structure. The Top-2 nodes are likely "Super-Hubs" (e.g., automated bots or top moderators) that already connect to the majority of the reachable "Giant Component." Adding 8 more seeds (Top 3-10) adds very little unique reach because their neighborhoods heavily overlap with the Top-2. The remaining 90% of the network consists of disconnected components or peripheral nodes that cannot be reached regardless of how many central hubs you activate.