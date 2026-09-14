# Frust Math Ecosystem

The Frust standard library is supported by several high-performance math pods, tailored for real-time domains such as audio DSP, graphics, procedural generation, and graph topology.

## 1. `frust_dsp`
Core math for audio and signal processing.
* **`Complex`**: Complex number struct with `complex_add`, `complex_mul`, etc.
* **`fft_radix2`**: Fast Fourier Transform tailored for fixed-size audio buffers.
* **`biquad_process`**: Biquad filters (state and coefficients) for EQ and filtering.
* **Windows**: `window_hann` and `window_hamming` for smoothing signal blocks.

## 2. `frust_noise`
High-speed random number generation and procedural noise.
* **`prng_xoshiro256_next`**: Extremely fast, non-cryptographic PRNG.
* **Perlin Noise**: `perlin_1d`, `perlin_2d`, `perlin_3d`.
* **Simplex Noise**: `simplex_2d`, `simplex_3d` for artifact-free procedural textures.
* **Distributions**: `dist_uniform`.

## 3. `frust_geo`
Spatial mathematics. Depends on `frust_linalg`.
* **Bounding Volumes**: `AABB` and intersection tests (`aabb_intersects`).
* **Raycasting**: `Ray` struct and `ray_intersect_aabb`.
* **Splines**: `curve_bezier_quadratic` for camera paths and audio envelopes.

## 4. `frust_graph`
Graph data structures and algorithms.
* **Nodes and Edges**: `GraphNode`, `GraphEdge`.
* **Pathfinding**: `path_find_shortest` (A* and Dijkstra).
* **Topology**: `clustering_score` (foundational for LiteSemRAG topological modeling).

---
*To use any of these in your project, add them to your `frate.json` dependencies and use `frate update`.*
