# Quick Start Guide

Get DoggoSim running in 2 minutes.

## 1. Install Dependencies

```bash
pip install -r requirements.txt
```

## 2. Run Simulation

```bash
python load_mini_dog.py
```

You should see:
- PyBullet GUI window opens
- Robot spawns on a plane
- 4 sliders appear in the GUI

## 3. Control the Robot

Drag the sliders in the PyBullet window:

| Slider | Effect |
|--------|--------|
| Step Length | How far the legs swing (negative = left, positive = right) |
| Yaw Rate | Turning speed (negative = turn left, positive = turn right) |
| Lateral Fraction | Side-to-side motion (negative = lean left, positive = lean right) |
| Clearance Height | How high legs lift (higher = more knee bend) |

## 4. Collect Data

As you move the sliders:
- `gait_log.csv` is being written with joint angles
- Exit the simulation (close window)
- The CSV file is saved with all recorded data

## 5. Analyze Results

```bash
python analyze_gait.py
```

This will:
- Print statistics about your gait
- Generate `gait_analysis.png` with 4 plots
- Show matplotlib window

## Keyboard Tips

- **Close window** = Exit simulation and save data
- **Move mouse to slider** = Click and drag to control value
- **PyBullet keyboard** = Use built-in controls (see GUI)

## Common Issues

**Q: Nothing appears when I run the script**
- Make sure you have a display (headless servers need X11 or VirtualDisplay)
- Check PyBullet installed: `python -c "import pybullet; print(pybullet.__version__)"`

**Q: Robot doesn't move**
- The robot only moves when slider values change from default (0.0)
- Try dragging Step Length slider to the right
- Robot needs Clearance Height > 0 to show leg motion

**Q: CSV file is empty**
- Give the simulation a few seconds to run
- Move the sliders to generate interesting data
- Check gait_log.csv exists in current directory

**Q: Analysis script crashes**
- Make sure you ran the simulation first (gait_log.csv must exist)
- Check pandas installed: `pip install pandas matplotlib`

## Next Steps

- Edit `load_mini_dog.py` to change gait parameters (lines 75-78)
- Modify slider ranges in `addUserDebugParameter()` calls (lines 48-51)
- Create new analysis scripts using the CSV data
- Experiment with different robot URDFs

For more details, see [README.md](README.md)
