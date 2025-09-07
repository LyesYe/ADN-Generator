# DNA Verification Simulation - Octopouce Project

A Python-based DNA verification tool that simulates genetic sequence analysis with immersive 3D visualization and alert systems.

## 🧬 Overview

This application allows you to verify DNA sequences against a reference genome. When the correct sequence is detected, it triggers an immersive experience with:

- 3D DNA double helix visualization
- Audio alert system
- Terminal-based visual effects
- Simulated organism activation sequence

## 🎨 Visual Identity

- **Colors**: White, Black, Blue (#0203f7)
- **Style**: Dark background with scientific terminal aesthetic
- **Effects**: Blinking alerts, 3D wireframe DNA rendering

## 📋 Requirements

- Python 3.7+
- matplotlib (for 3D visualization)
- numpy (for mathematical operations)
- pygame (for audio alerts)

## 🚀 Installation

1. Clone or download this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

### Basic Command
```bash
python simulate.py <dna_file>
```

### Examples

**Test with correct DNA sequence:**
```bash
python simulate.py target_adn.txt
```

**Test with incorrect DNA sequence:**
```bash
python simulate.py wrong_adn.txt
```

## 📁 File Structure

```
ADN Generator/
├── simulate.py          # Main simulation script
├── target_adn.txt       # Correct DNA sequence file
├── wrong_adn.txt        # Incorrect DNA sequence file
├── requirements.txt     # Python dependencies
├── contexte.md         # Project context document
└── README.md           # This file
```

## 🧪 DNA File Format

DNA files should contain a single line with the DNA sequence using standard nucleotide notation:
- A (Adenine)
- T (Thymine)
- G (Guanine)
- C (Cytosine)

Example:
```
ATGCGTACGTTAG
```

## 🎯 Expected Behavior

### Correct Sequence
When the DNA sequence matches the expected pattern:
1. Confirmation message appears
2. "DNA IS ALIVE" alert sequence begins
3. Audio alerts start playing (if pygame available)
4. 3D DNA helix visualization launches
5. Emergency protocol messages display

### Incorrect Sequence
When the DNA sequence doesn't match:
```
Wrong DNA file. Sequence does not match.
Please verify your data and try again.
```

## 🔧 Technical Features

- **3D Visualization**: Rotating DNA double helix using matplotlib
- **Audio System**: Alert sounds using pygame
- **Terminal Effects**: Colored text, blinking alerts
- **Error Handling**: Graceful degradation when dependencies unavailable
- **Cross-platform**: Works on Windows, macOS, and Linux

## 🎮 Game Master Notes

This tool is designed for educational storytelling purposes. The "virus activation" sequence is purely simulated and creates an immersive experience for learning about:

- Bioinformatics tools
- DNA sequence analysis
- Responsible use of scientific software
- Git and open-source workflows

## 🛠️ Troubleshooting

**No 3D visualization:**
- Install matplotlib: `pip install matplotlib`

**No audio alerts:**
- Install pygame: `pip install pygame`

**File not found errors:**
- Ensure DNA files are in the same directory as simulate.py
- Check file paths and names

## 📄 License

This project is part of the Octopouce educational initiative.

---

**⚠️ Disclaimer**: This is a simulation tool for educational purposes. No actual biological processes are involved.