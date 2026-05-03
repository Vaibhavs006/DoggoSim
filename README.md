# DoggoSim - Quadruped Robot Simulation

A PyBullet-based simulation of a simple quadruped robot with interactive gait control and data logging.

## Features

- **Quadruped Robot Model**: Mini dog URDF with 4 legs (8 joints total)
- **Interactive Gait Control**: 4 real-time PyBullet GUI sliders
  - Step Length (-0.10 to 0.10)
  - Yaw Rate (-0.30 to 0.30)
  - Lateral Fraction (-0.10 to 0.10)
  - Clearance Height (0.02 to 0.12)
- **Trot Gait**: Diagonal pairs move together in coordinated motion
- **Data Logging**: CSV export of joint angles for gait analysis
- **Visualization**: Matplotlib plots for gait analysis

## Project Structure

```
DoggoSim/
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── .gitignore               # Git ignore rules
├── mini_dog.urdf            # Robot URDF model
├── load_mini_dog.py         # Main simulation script
├── analyze_gait.py          # Data analysis script
├── gait_log.csv             # Generated gait data (ignored)
└── gait_analysis.png        # Generated plot (ignored)
```

## Installation

### Requirements
- Python 3.7+
- PyBullet
- pandas (for analysis)
- matplotlib (for visualization)

### Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/DoggoSim.git
cd DoggoSim

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Run Simulation

```bash
python load_mini_dog.py
```

The PyBullet GUI will open with:
- A quadruped robot standing on a plane
- 4 interactive sliders for gait control
- Real-time data logging to `gait_log.csv`

**Controls:**
- Move sliders to control robot motion
- Close window to exit and save data

### Analyze Gait Data

```bash
python analyze_gait.py
```

This will:
- Load the CSV data
- Print statistics (joint ranges, averages)
- Generate a 4-panel visualization
- Save plot to `gait_analysis.png`

## Robot Model

The `mini_dog.urdf` defines:
- **Base Link**: 0.3×0.2×0.1m box body
- **4 Legs** (front_left, front_right, back_left, back_right):
  - Each leg has 2 links: upper_leg, lower_leg
  - Each leg has 2 joints: hip_joint, knee_joint
- **Materials**: Blue body, red upper legs, green lower legs
- **Box Geometry**: Simple, beginner-friendly design

### Joint Indices

| Index | Name | Type |
|-------|------|------|
| 0 | front_left_hip | revolute |
| 1 | front_left_knee | revolute |
| 2 | front_right_hip | revolute |
| 3 | front_right_knee | revolute |
| 4 | back_left_hip | revolute |
| 5 | back_left_knee | revolute |
| 6 | back_right_hip | revolute |
| 7 | back_right_knee | revolute |

## Gait Description

**Trot Gait** - Diagonal pairs move together:
- **Pair 1**: front_left + back_right (phase = 0°)
- **Pair 2**: front_right + back_left (phase = 180°)

This creates a stable, alternating gait pattern with two legs in contact with the ground at all times.

## Data Format

`gait_log.csv` contains:
```
time,front_left_hip,front_left_knee,front_right_hip,front_right_knee,back_left_hip,back_left_knee,back_right_hip,back_right_knee
0.0,0.001,-0.234,0.002,-0.231,-0.001,-0.235,0.003,-0.230
...
```

- **Sampling**: 1 row per 10 simulation steps
- **Rate**: ~24 Hz (240 Hz simulation / 10)
- **Values**: Time (seconds) + 8 joint angles (radians)

## Troubleshooting

### ImportError: No module named 'pybullet'
```bash
pip install pybullet
```

### CSV file is empty
- Wait a few seconds for logging to begin
- Check that the simulation window is open and active
- Verify `gait_log.csv` has the correct header

### Robot not moving
- Make sure sliders are not at default (0.0) positions
- Try increasing Step Length slider
- Check that GUI is not frozen

## Future Enhancements

- [ ] Multi-leg configurations
- [ ] Learning-based gait optimization
- [ ] Real-time joint impedance control
- [ ] 3D trajectory tracking
- [ ] Different gait patterns (gallop, pace, bound)

## References

- [PyBullet Documentation](https://pybullet.org/)
- [URDF Format](http://wiki.ros.org/urdf)
- [Quadruped Locomotion](https://en.wikipedia.org/wiki/Gait)

## License

MIT License - See LICENSE file for details

## Author

Created for robotics simulation and gait analysis education.

## Contributing

Contributions welcome! Please fork and submit pull requests.
