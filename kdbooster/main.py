import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from kdbooster.find_density_regions import find_density_regions
from kdbooster.match_densities import match_densities

class KDBooster:
  def __init__(self, bandwidth=0.2, grid_size=1000, min_prominence=0.01, k=1.0):
    self.bw = bandwidth
    self.gs = grid_size
    self.mp = min_prominence
    self.k = k
    self.rdf = None
  
  def fit(self, y):
    x = np.log(np.abs(y) + 0.001) * np.sign(y)
    mm_scaler = MinMaxScaler()
    self.rdf = find_density_regions(x, self.bw, self.gs, self.mp)
    new_x = match_densities(self.rdf, x, self.k)
    new_x = mm_scaler.fit_transform(new_x.reshape(-1, 1)).flatten()
    return new_x
