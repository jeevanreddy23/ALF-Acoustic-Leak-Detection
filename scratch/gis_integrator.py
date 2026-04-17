import numpy as np
from dataclasses import dataclass
from typing import List, Optional, Tuple, Final

@dataclass(frozen=True)
class WaterAsset:
    asset_id: str
    material: str
    diameter_mm: int
    lat: float
    lon: float
    depth_m: float

class GISVerificationAgent:
    """
    Agent for Path B: Spatial/Asset Verification.
    Cross-references User GPS with Data.NSW Asset Registry.
    """
    
    def __init__(self) -> None:
        # Mocked Sydney Water Assets for Western Sydney Aerotropolis
        self.asset_registry: Final[List[WaterAsset]] = [
            WaterAsset("SW-101", "DUCTILE_IRON", 150, -33.8812, 150.7441, 1.2),
            WaterAsset("SW-102", "HDPE", 100, -33.8820, 150.7450, 0.8),
            WaterAsset("SW-103", "PVC", 225, -33.8805, 150.7435, 1.5),
            WaterAsset("SW-104", "CAST_IRON", 300, -33.8830, 150.7460, 2.0)
        ]

    def haversine_distance(self, lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """Calculates distance between two points in meters."""
        r_earth: Final[float] = 6371000.0  # Radius of Earth in meters
        phi1: float = float(np.radians(lat1))
        phi2: float = float(np.radians(lat2))
        dphi: float = float(np.radians(lat2 - lat1))
        dlambda: float = float(np.radians(lon2 - lon1))
        
        a: float = float(np.sin(dphi/2)**2 + np.cos(phi1)*np.cos(phi2)*np.sin(dlambda/2)**2)
        c: float = 2.0 * float(np.arctan2(np.sqrt(a), np.sqrt(1.0-a)))
        return r_earth * c

    def get_nearest_asset(self, user_lat: float, user_lon: float, radius_m: float = 5.0) -> Optional[WaterAsset]:
        """Returns the nearest asset within the search radius."""
        nearest: Optional[WaterAsset] = None
        min_dist: float = radius_m
        
        for asset in self.asset_registry:
            dist: float = self.haversine_distance(user_lat, user_lon, asset.lat, asset.lon)
            if dist <= min_dist:
                min_dist = dist
                nearest = asset
        
        return nearest

    def verify_spatial_consistency(self, user_lat: float, user_lon: float) -> Tuple[bool, float, Optional[WaterAsset]]:
        """Path B Verification: Returns (Success, Confidence, Asset)."""
        asset: Optional[WaterAsset] = self.get_nearest_asset(user_lat, user_lon)
        if asset:
            return (True, 1.0, asset)
        return (False, 0.0, None)

if __name__ == "__main__":
    agent = GISVerificationAgent()
    u_lat, u_lon = -33.8812, 150.7441
    success, conf, asset = agent.verify_spatial_consistency(u_lat, u_lon)
    print(f"Test 1 (Direct Hit): {'SECURED' if success else 'FAILED'}")
    if asset:
        print(f"  Asset Found: {asset.asset_id} ({asset.material}, {asset.diameter_mm}mm)")
