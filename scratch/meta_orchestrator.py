import json
from typing import List, Dict

class MetaReasoningEngine:
    """
    The Meta-Prompting Layer. 
    Implements recursive self-critique and probabilistic verification 
    for the ALF Engineering Pipeline.
    """
    
    def __init__(self, master_report: dict):
        self.report = master_report
        self.critique_history = []

    def verify_nli_logic(self) -> Dict:
        """
        Meta-check: Does the pipe material transition logically match the frequency peak?
        Inference Rule: If material is PVC (low conductivity), is the bandpass restricted?
        """
        physics = self.report.get("physics_parameters", {})
        asset = self.report.get("asset_context", {})
        
        # Meta-Prompt Simulation Logic:
        # Prompt: "Analytically critique the relationship between %material% and %bandpass%."
        material = asset.get("material")
        bandpass = physics.get("bandpass_range")
        
        is_consistent = True
        critique = "Consistency Verified."
        
        if material in ["PVC", "HDPE"] and "2000" in bandpass:
            is_consistent = False
            critique = "WARNING: PVC/HDPE attenuation profiles suggest high-frequency data is likely noise. Bandpass should be < 1kHz."
            
        return {"check": "Physics Consistency", "is_consistent": is_consistent, "critique": critique}

    def verify_tri_path_resonance(self) -> Dict:
        """
        Meta-check: Do the three paths resonate? 
        A 'Confirmed Leak' with only 1 Path as 'SECURED' is a logic failure.
        """
        paths = self.report.get("verification_paths", {})
        valid_paths = [v for v in paths.values() if "VALID" in v or "SECURED" in v or "9" in v] # simplified check
        
        is_consistent = len(valid_paths) >= 2
        critique = "Multiple verification paths show high-confidence correlation." if is_consistent else "Insufficient path resonance."
        
        return {"check": "Tri-Path Resonance", "is_consistent": is_consistent, "critique": critique}

    def run_meta_inference(self) -> dict:
        """
        Final probabilistic verification after self-critique.
        """
        checks = [
            self.verify_nli_logic(),
            self.verify_tri_path_resonance()
        ]
        
        meta_confidence_adjustment = sum([1 if c["is_consistent"] else -0.5 for c in checks]) * 0.05
        
        original_conf = self.report.get("total_confidence", 0)
        final_conf = min(100, original_conf * (1 + meta_confidence_adjustment))
        
        return {
            "original_report": self.report,
            "meta_critique": checks,
            "final_verified_confidence": round(final_conf, 2),
            "logic_status": "HARDENED" if all(c["is_consistent"] for c in checks) else "DEGRADED"
        }

if __name__ == "__main__":
    # Mock a report from the Master Inference
    mock_report = {
        "status": "CONFIRMED LEAK",
        "total_confidence": 95.24,
        "asset_context": {"id": "SW-101", "material": "CAST_IRON", "diameter": 150},
        "physics_parameters": {"bandpass_range": "500.0-2000.0 Hz", "estimated_depth": 1.2},
        "verification_paths": {
            "A_Acoustic": "VALID",
            "B_Spatial": "SECURED",
            "C_Telemetry": "93.4% Confidence"
        }
    }
    
    meta_engine = MetaReasoningEngine(mock_report)
    final_verification = meta_engine.run_meta_inference()
    
    print(json.dumps(final_verification, indent=4))
