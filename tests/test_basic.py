import pytest
import numpy as np
from kdbooster.main import KDBooster

def test_kdbooster_fit():
  x = [0.8, 1.0, 1.15, 1.61, 1.63, 1.65, 1.67, 1.85, 1.95, 2.00]
  t = [0.0, 0.243, 0.396, 0.763, 0.777, 0.79, 0.803, 0.915, 0.972, 1.0]
  kdb = KDBooster()
  res = np.round(kdb.fit(x), 3)
  expected = np.round(np.array(t), 3)
  np.testing.assert_allclose(res, expected, rtol=1e-3, err_msg="Test Failed")
