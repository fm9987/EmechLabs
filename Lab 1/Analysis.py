import numpy as np
from Block import main as block
from Series import main as series
from Parallel import main as parallel


Results = []
for i in block():
    Results.append(i)
for i in series():
    Results.append(i)
for i in parallel():
    Results.append(i)
for i in Results:
    print(i)