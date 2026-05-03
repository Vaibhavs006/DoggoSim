# DoggoSim Project Structure

```
DoggoSim/
│
├── README.md                    # Main documentation
├── QUICKSTART.md                # Quick start guide
├── LICENSE                      # MIT License
├── requirements.txt             # Python dependencies
├── setup.py                     # Setup script for pip install
├── .gitignore                   # Git ignore rules
│
├── mini_dog.urdf               # Robot URDF model (4-leg quadruped)
├── load_mini_dog.py            # Main simulation script
│   ├── PyBullet setup
│   ├── Robot loading
│   ├── GUI sliders (Step Length, Yaw Rate, Lateral Fraction, Clearance Height)
│   ├── Trot gait implementation
│   └── CSV logging
│
├── analyze_gait.py             # Data analysis and visualization
│   ├── Load gait_log.csv
│   ├── Print statistics
│   └── Generate 4-panel plots
│
├── gait_log.csv                # Generated: Joint angle data (ignored by git)
└── gait_analysis.png           # Generated: Analysis plots (ignored by git)
```

## Files Description

### Core Files
- `mini_dog.urdf` - URDF robot model (static)
- `load_mini_dog.py` - Main simulation entry point
- `analyze_gait.py` - Post-simulation analysis

### Documentation
- `README.md` - Comprehensive documentation
- `QUICKSTART.md` - Get started in 2 minutes
- `setup.py` - Installation script
- `requirements.txt` - Dependencies

### Configuration
- `LICENSE` - MIT License
- `.gitignore` - Git configuration
- `setup.py` - Python packaging

### Generated (Not Tracked)
- `gait_log.csv` - Output data
- `gait_analysis.png` - Output visualization

## Getting Started

1. Clone the repo
2. Run `pip install -r requirements.txt`
3. Run `python load_mini_dog.py`
4. After simulation, run `python analyze_gait.py`

See QUICKSTART.md for detailed instructions.
