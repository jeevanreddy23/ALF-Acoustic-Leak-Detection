import unittest
import sys
import os
import numpy as np

# Ensure paths are correct for local imports in scratch
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'scratch'))

from physics_engine import ALFPhysicsEngine
from gis_integrator import GISVerificationAgent, WaterAsset
from data_analyzer import TelemetryFusionAgent

class TestALFPhysics(unittest.TestCase):
    def setUp(self):
        self.engine = ALFPhysicsEngine(pipe_type="DUCTILE_IRON")

    def test_bandpass_inference(self):
        low, high = self.engine.infer_bandpass_window()
        self.assertEqual(low, 500.0)
        self.assertEqual(high, 1500.0)

    def test_plastic_bandpass(self):
        plastic_engine = ALFPhysicsEngine(pipe_type="HDPE")
        low, high = plastic_engine.infer_bandpass_window()
        self.assertEqual(low, 400.0)
        self.assertTrue(high < 1000.0)

    def test_attenuation_calculation(self):
        loss = self.engine.calculate_attenuation(1000.0, 5.0)
        self.assertGreater(loss, 0)
        self.assertIsInstance(loss, float)

class TestALFGIS(unittest.TestCase):
    def setUp(self):
        self.agent = GISVerificationAgent()

    def test_haversine(self):
        # Distance from point to itself should be 0
        dist = self.agent.haversine_distance(-33.8812, 150.7441, -33.8812, 150.7441)
        self.assertAlmostEqual(dist, 0, places=2)

    def test_asset_match(self):
        success, conf, asset = self.agent.verify_spatial_consistency(-33.8812, 150.7441)
        self.assertTrue(success)
        self.assertEqual(asset.asset_id, "SW-101")

    def test_asset_fail_zone(self):
        success, conf, asset = self.agent.verify_spatial_consistency(-33.0, 150.0)
        self.assertFalse(success)
        self.assertIsNone(asset)

class TestALFTelemetry(unittest.TestCase):
    def setUp(self):
        # Using the actual dataset path provided by user
        self.data_path = r"C:\Users\pored\Downloads\water_leak_detection_1000_rows.csv"
        self.agent = TelemetryFusionAgent(self.data_path)

    def test_baseline(self):
        stats = self.agent.get_baseline_stats()
        self.assertIn("avg_pressure", stats)
        self.assertGreater(stats["avg_pressure"], 0)

    def test_confidence_logic(self):
        # Simulate a pressure drop
        conf = self.agent.calculate_telemetric_confidence("S001", 1.0, 0.0)
        self.assertGreater(conf, 0.9)

if __name__ == "__main__":
    unittest.main()
