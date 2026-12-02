# TUM Algo – Exercises

Exercise submissions of Tao-Sihao. Each exercise lives in its own folder `exN/`.

| Exercise | Topic | Files |
|---|---|---|
| [ex4](ex4/) | NetworkX tutorial: graph basics, layouts, degree distributions, IMDB co-star graph | [`networkx-tutorial.ipynb`](ex4/networkx-tutorial.ipynb) |
| [ex5](ex5/) | PageRank from scratch (dense + sparse power iteration) on EPL 2024/25 and Wiki-Vote | [`ex10.ipynb`](ex5/ex10.ipynb) |
| [ex6](ex6/) | SBM fitting (spectral + k-means), Independent Cascade + greedy influence maximization, DeGroot opinion dynamics; IMDb co-star graph and Eurovision voting 2007–2026 | [`ex6.ipynb`](ex6/ex6.ipynb) |

## Running

```bash
pip install networkx pandas matplotlib scipy scikit-learn jupyter
jupyter notebook ex4/networkx-tutorial.ipynb
jupyter notebook ex5/ex10.ipynb
jupyter notebook ex6/ex6.ipynb
```

## Notes on ex4

- `sierpinski.txt` (Task 2) was not part of the provided material. The notebook generates a level-4 Sierpinski gasket edge list in the same `u v` format when the file is missing. Drop in the original file to use it instead.
- Task 3 uses `imdb_top100.csv`, which is the file that was provided (the task text mentions `imdb_top250.csv`).
- The saved co-star graph (k = 1, num_stars = 10) is `imdb_costar_k1_s10.gml` / `.graphml`.

## Notes on ex5

- The notebook is called `ex10.ipynb` (title "EX10: Implement PageRank") as provided; it lives in `ex5/`.
- EPL graph: edge A → B if B beat A in 2024/25 (350 matches in the file). Repeated wins over the same opponent collapse into one edge (simple `DiGraph`).
- `pagerank_step` uses `float64` instead of the starter's `float32`, so the L1 tolerance of 1e-6 is reached reliably.
- The 3.5 check converts the `nx.pagerank` dict to an array in node order before comparing (the starter compared a dict to an array).
- Wiki-Vote is only run with the sparse implementation (a dense 7115 × 7115 matrix would be ~0.4 GB).

## Notes on ex6

- Ungraded exercise. All empty functions are implemented and the discussion questions are answered in markdown cells right after each question block.
- `spectral_embedding` uses the normalised adjacency $D^{-1/2} A D^{-1/2}$ with ASE scaling $U|\Lambda|^{1/2}$; on the synthetic SBM it recovers the true blocks exactly (ARI = 1.0).
- `greedy_influence_maximization` evaluates all candidates of one round with the same random seed (common random numbers), so marginal gains are compared on the same coin flips.
- Section 6 (Eurovision): `eurovision_final_votes.csv` is built by `build_eurovision_csv.py` from [EurovisionAPI/dataset](https://github.com/EurovisionAPI/dataset), grand finals 2007–2026 (19 finals, 2020 cancelled), total points (jury + televote), "Rest of the World" vote dropped. $W_{ij}$ = average points per year where $i$ voted and $j$ was in the final (pairs with < 3 shared years dropped); binary graph = top-5 recipients per voter.
- The provided `hagelloch_em.ipynb` (EM for transmission probabilities, already complete) and `hagelloch.csv` are included unchanged.
