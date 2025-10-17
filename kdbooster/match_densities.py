import numpy as np
import pandas as pd

def match_densities(region_df, x, k):
  """
  Matches densities of regions to the maximal density multiplied by a factor k.
  """
  x = np.asarray(x)
  new_x = np.copy(x)
  max_density_idx = region_df['density'].idxmax()
  max_density = region_df.loc[max_density_idx, 'density']
  for _, region in region_df.iterrows():
    region_min = region['min']
    region_max = region['max']
    region_density = region['density']
    mask = (x >= region_min) & (x <= region_max)
    x_region = x[mask]
    if len(x_region) == 0:
      continue
    if region_density == max_density:
      continue
    region_mean = x_region.mean()
    scale = (region_density / max_density) if max_density > 0 else 1.0
    new_region = region_mean + (x_region - region_mean) * scale * k
    new_x[mask] = new_region
  return new_x
