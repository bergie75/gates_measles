import numpy as np
import pandas as pd
import os

rng = np.random.default_rng()
x=np.array([5,3,4,5,6])
print(rng.binomial(x, np.array([0.4,1,0,0.5,0.2])))