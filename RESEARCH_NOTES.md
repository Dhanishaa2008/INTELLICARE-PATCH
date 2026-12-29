# Research notes — IntelliCare Patch

## Research motivation
Cardiovascular diseases motivate early identification and continuous monitoring. MicroRNAs (miRNAs) are being investigated as potential biomarkers. Research has explored miRNA expression patterns for cardiovascular disease association, diagnostic potential and predictive analysis.

## Research gap from the presentation
The research workflow commonly described in the presentation is:

Patient sample → Laboratory analysis → miRNA detection → Biomarker/risk identification.

The identified opportunity is a practical way to connect molecular information with continuous physiological monitoring.

## Proposed multi-layer architecture
1. **Physiological layer:** ECG, heart rate, SpO₂ and temperature.
2. **Molecular layer:** future miRNA sensing. This is not implemented in this repository.
3. **Intelligence layer:** edge processing and AI/ML pattern analysis.
4. **Connectivity layer:** IoT communication and healthcare dashboard.

## Edge processing concept
Sensor data → noise filtering → signal-quality check → feature extraction → unusual-pattern detection → relevant data transmission.

The current software is a simplified demonstration. It does not implement a validated ECG filter, medical feature extraction, or a trained clinical ML model.

## Safety and research limitations
- The dashboard values may be simulated.
- A raw ADC trace is not a diagnostic ECG.
- miRNA is a proposed future sensing layer, not a working sensor here.
- Threshold flags are illustrative software behaviour only.
- No risk score in this project should be interpreted as a probability of disease.
- Clinical use would require validated sensors, reliable molecular sampling, robust AI validation, cybersecurity, privacy protections, ethics approval and clinical validation.
