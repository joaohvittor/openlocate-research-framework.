# Architecture

OpenLocate follows a modular and layered architecture.

## Layers

### 1. Core
- Image preprocessing
- Face encoding
- Similarity computation
- Explainability metrics

### 2. Modules
- Face similarity engine
- Age progression (experimental)
- Controlled suspect comparison

### 3. Domain
- Case entity models
- Structured metadata templates

### 4. Compliance
- Legal documentation
- Ethical guidelines
- Risk boundaries

### 5. Interface
- CLI for controlled execution

## Design Goals

- No persistent biometric storage
- No mass search capability
- Offline-first design
- Transparent scoring logic