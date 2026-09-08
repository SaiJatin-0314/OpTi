import numpy as np

dice= np.random.default_rng(seed=1)

print(dice.integers(low=1, high=6,))