# Technical Specification: Acoustic Leak Fingerprinting (ALF)
## Version 1.0.0 | Project: NSW Water Utility NDT Infrastructure

### 1. Executive Summary
This document outlines the engineering roadmap for **Acoustic Leak Fingerprinting (ALF)**, a mobile-first Non-Destructive Testing (NDT) tool designed for the Western Sydney Aerotropolis expansion. The system integrates Natural Language Inference (NLI) to correlate geotechnical metadata with acoustic signal processing, ensuring high-fidelity leak detection in high-attenuation environments.

---

### 2. Signal Physics & Attenuation Modeling
#### 2.1 Wave Propagation in Sydney Soil Profiles
The Western Sydney basin is dominated by Wianamatta Group shales and Bringelly Clay. Signal attenuation $\alpha$ is modeled as:

$$ \alpha(f) = \alpha_{geo} + \alpha_{pipe} + \alpha_{geom} $$

Where:
- $\alpha_{geo}$ is the soil damping factor (high for Bringelly Clay).
- $\alpha_{pipe}$ is the material-specific loss.
- $\alpha_{geom}$ is the geometric spreading loss ($1/r^n$).

#### 2.2 Phase Velocity ($V_p$) Dynamics
NLI-driven inference adjust the propagation model based on material transitions:
- **Cast Iron (CI):** $V_p \approx 3000-5000 \text{ m/s}$ (High conductivity, dispersive).
- **HDPE/PVC:** $V_p \approx 400-600 \text{ m/s}$ (High damping, low-pass characteristic).

The tool dynamically shifts the bandpass filter window $[f_{low}, f_{high}]$ where $500\text{Hz} \le f \le 2\text{kHz}$.

---

### 3. Acoustic Pipeline & Verification (Self-Consistency)
#### 3.1 Feature Extraction
For environments with ambient noise $\approx 70\text{dB}$, the system utilizes a 13-coefficient Mel-Frequency Cepstral Coefficient (MFCC) extraction.

**Verification Logic (The Tri-Path Paradigm):**
1. **Path A (Spectral):** MFCC signature density vs. known LeakDB profiles.
2. **Path B (Spatial):** NLI-check against Data.NSW GIS asset depth and material metadata.
3. **Path C (Temporal):** Signal stationarity test (Transient vs. Continuous).

#### 3.2 Consistency Threshold
A "Confirmed Leak" alert is only triggered if:
$$ \text{Confidence}_{\text{Total}} = \sum_{i \in \{A, B, C\}} w_i \cdot P_i > 0.95 $$
where $w_i$ represents the environmental weighting factor.

---

### 4. Implementation Roadmap

#### Phase 1: The "Brain" (Signal Processing Backend)
- **Engine:** Python / Librosa / SciPy.
- **Goal:** Robust probabilistic inference engine.
- **Tasks:**
    - Implementation of Adaptive Bandpass Filtering.
    - Integration of Sydney Soil Attenuation LUTs (Look-Up Tables).
    - Development of the "Tri-Path" Verification Agent.

#### Phase 2: The "Scaffolding" (Mobile Frontend)
- **Framework:** React Native / Expo.
- **Goal:** Field-ready data ingestion and visualization.
- **Tasks:**
    - Real-time FFT visualization.
    - GIS Map integration (OpenLayers/Mapbox + Data.NSW APIs).
    - "Leak Location Memo" auto-generator (Sydney Water NRW compliant).

---

### 5. Compliance & Reporting
Aligned with **Sydney Water 2026 Non-Revenue Water (NRW)** standards, the tool exports structured JSON-LD and PDF memos to streamline the "Find & Fix" lifecycle for NSW field contractors.
