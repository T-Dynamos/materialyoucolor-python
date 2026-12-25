"""Settings for the whole library."""

# Cache sizes. A cached result takes about 300 bytes.

# HctSolver.solve_to_int(), one scheme needs 85 to 575 results
SOLVER_CACHE_SIZE = 1024

# find_best_tone_for_chroma(), one scheme needs 2 to 7 results
BEST_TONE_CACHE_SIZE = 256
