import numpy as np
import pandas as pd
from sklearn.neighbors import KernelDensity
from scipy.signal import find_peaks

def find_density_regions(x, bandwidth=0.2, grid_size=1000, min_prominence=0.01):
  """
  Finds regions of different density in a 1D dataset using Kernel Density
  Estimation (KDE).
  """
  x = np.asarray(x)
  x_min, x_max = x.min(), x.max()
  grid = np.linspace(x_min, x_max, grid_size).reshape(-1, 1)
  kde = KernelDensity(kernel='gaussian', bandwidth=bandwidth)
  kde.fit(x.reshape(-1, 1))
  log_density = kde.score_samples(grid)
  density = np.exp(log_density)
  minima, _ = find_peaks(-density, prominence=min_prominence)
  borders = np.concatenate(([0], minima, [grid_size - 1]))
  regions = []
  for i in range(len(borders) - 1):
    region_min = grid[borders[i]][0]
    region_max = grid[borders[i+1]][0]
    region_density = density[borders[i]:borders[i+1]+1].mean()
    regions.append({'region_id': i+1, 
                    'min': region_min, 
                    'max': region_max, 
                    'density': region_density})
  return pd.DataFrame(regions)
