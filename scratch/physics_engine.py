import numpy as np
from dataclasses import dataclass
from typing import Dict, Tuple, Final

@dataclass(frozen=True)
class SoilProfile:
    name: str
    damping_factor: float  # alpha_geo
    density: float         # kg/m^3

@dataclass(frozen=True)
class PipeMaterial:
    name: str
    vp_nominal: float      # m/s
    damping_ratio: float   # pipe material damping
    spectral_profile: str  # 'whistle', 'hum', etc.

class ALFPhysicsEngine:
    """
    Lead Geotechnical Engineer's Signal Inference Engine.
    Models the attenuation and velocity shifts for NSW Water Infrastructure.
    """
    
    SOIL_PROFILES: Final[Dict[str, SoilProfile]] = {
        "BRINGELLY_CLAY": SoilProfile("Bringelly Clay", 0.08, 1900),
        "ASHFIELD_SHALE": SoilProfile("Ashfield Shale", 0.03, 2300),
        "LUDDENHAM_SOIL": SoilProfile("Luddenham Soil", 0.05, 1850)
    }
    
    PIPE_MATERIALS: Final[Dict[str, PipeMaterial]] = {
        "CAST_IRON": PipeMaterial("Cast Iron", 4500.0, 0.01, "whistle"),
        "HDPE": PipeMaterial("HDPE", 500.0, 0.15, "hum"),
        "PVC": PipeMaterial("PVC", 600.0, 0.12, "hum"),
        "DUCTILE_IRON": PipeMaterial("Ductile Iron", 4100.0, 0.02, "whistle")
    }

    def __init__(self, soil_type: str = "BRINGELLY_CLAY", pipe_type: str = "DUCTILE_IRON") -> None:
        self.soil: SoilProfile = self.SOIL_PROFILES.get(soil_type, self.SOIL_PROFILES["BRINGELLY_CLAY"])
        self.pipe: PipeMaterial = self.PIPE_MATERIALS.get(pipe_type, self.PIPE_MATERIALS["DUCTILE_IRON"])

    def calculate_transfer_function(self, frequency: float) -> float:
        """
        Models the Material Dampening Transfer Function.
        Returns a gain factor [0, 1].
        """
        if self.pipe.vp_nominal > 3000:
            return 1.0 if frequency > 500 else 0.4
        return 1.0 if frequency < 800 else 0.2

    def calculate_attenuation(self, frequency: float, distance: float) -> float:
        r"""
        Calculates signal loss alpha in dB.
        LaTeX: \alpha = \alpha_{geo} \cdot f + \alpha_{pipe} + 20 \log_{10}(r)
        """
        t_func: float = self.calculate_transfer_function(frequency)
        gain_db: float = float(20 * np.log10(t_func)) if t_func > 0 else -100.0
        
        alpha_geo: float = self.soil.damping_factor * (frequency / 1000.0)
        alpha_pipe: float = self.pipe.damping_ratio * 10.0
        alpha_geom: float = float(20 * np.log10(max(distance, 0.1)))
        
        return (alpha_geo * distance) + alpha_pipe + alpha_geom - gain_db

    def infer_bandpass_window(self) -> Tuple[float, float]:
        """Tuned for 'Leak Zone' (500-1500 Hz) vs Background Noise."""
        if self.pipe.vp_nominal < 1000:
            return (400.0, 900.0)
        return (500.0, 1500.0)

    def signal_to_noise_separation(self, ambient_noise_db: float, signal_db: float) -> bool:
        """Determines if 13-coefficient MFCC extraction is viable."""
        snr: float = signal_db - ambient_noise_db
        return not (ambient_noise_db > 65 and snr < 15)

class ALFSignatureMatcher:
    """Simulated 'Olaf' Signature Matching Engine."""
    
    SIGNATURE_MAP: Final[Dict[str, str]] = {
        "DUCTILE_IRON": "whistle",
        "CAST_IRON": "whistle",
        "HDPE": "hum",
        "PVC": "hum"
    }

    @staticmethod
    def match(material_key: str, detected_profile: str) -> float:
        """Matches detected fingerprint against LeakDB benchmarks."""
        target: str = ALFSignatureMatcher.SIGNATURE_MAP.get(material_key, "unknown")
        return 0.98 if target == detected_profile else 0.15

if __name__ == "__main__":
    engine = ALFPhysicsEngine(pipe_type="DUCTILE_IRON")
    f_min, f_max = engine.infer_bandpass_window()
    loss = engine.calculate_attenuation(1000.0, 5.0)
    
    print(f"LGA Target: Western Sydney Aerotropolis")
    print(f"Pipe Context: {engine.pipe.name}")
    print(f"Leak Zone Tuning: {f_min}Hz - {f_max}Hz")
    print(f"Estimated Attenuation (5m @ 1kHz): {loss:.2f} dB")
    
    # Match using the key instead of the display name
    match_conf = ALFSignatureMatcher.match("DUCTILE_IRON", "whistle")
    print(f"Olaf Signature Match Confidence: {match_conf * 100:.1f}%")
