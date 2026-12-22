import unittest
import numpy as np
from src.indices import (
    calculate_ndbi,
    calculate_ndvi,
    scale_surface_reflectance,
    scale_surface_temperature,
)


class TestLandsatRadiometry(unittest.TestCase):
    def test_surface_reflectance_scaling(self):
        # DN=20000 -> 20000 * 0.0000275 - 0.2 = 0.35
        dn = np.array([[20000]], dtype=np.float32)
        refl = scale_surface_reflectance(dn)
        self.assertAlmostEqual(float(refl[0, 0]), 0.35, places=4)

    def test_surface_temperature_scaling(self):
        # DN=45000 -> T_K = 45000 * 0.00341802 + 149.0 = 302.8109 K -> 29.6609 C
        dn = np.array([[45000]], dtype=np.float32)
        temp_k, temp_c = scale_surface_temperature(dn)
        self.assertAlmostEqual(float(temp_k[0, 0]), 302.8109, places=2)
        self.assertAlmostEqual(float(temp_c[0, 0]), 29.6609, places=2)

    def test_ndvi_healthy_vegetation_vs_bare(self):
        # High NIR, low Red -> positive NDVI
        red = np.array([[10000.0]])   # refl = 0.075
        nir = np.array([[25000.0]])   # refl = 0.4875
        ndvi = calculate_ndvi(red, nir)
        self.assertGreater(float(ndvi[0, 0]), 0.6)
        self.assertLessEqual(float(ndvi[0, 0]), 1.0)

    def test_ndbi_built_up_signal(self):
        # SWIR > NIR -> positive NDBI
        nir = np.array([[15000.0]])
        swir = np.array([[22000.0]])
        ndbi = calculate_ndbi(nir, swir)
        self.assertGreater(float(ndbi[0, 0]), 0.0)


if __name__ == "__main__":
    unittest.main()
