import pybullet as p
import pybullet_data
import time
import math
import csv
import os

# Connect to PyBullet GUI
client = p.connect(p.GUI)

# Set up data path for loading plane.urdf
p.setAdditionalSearchPath(pybullet_data.getDataPath())

# Set gravity
p.setGravity(0, 0, -9.81)

# Load plane
p.loadURDF("plane.urdf")
print("plane loaded")

# Load mini_dog robot at position [0, 0, 0.4]
robot = None
try:
    robot = p.loadURDF("mini_dog.urdf", basePosition=[0, 0, 0.4])
    print(f"robot loaded, robot id: {robot}")
except Exception as e:
    print(f"Exception loading mini_dog.urdf: {e}")

# Print all joint indices and names
if robot is not None:
    num_joints = p.getNumJoints(robot)
    print(f"\nTotal joints: {num_joints}\n")
    for i in range(num_joints):
        joint_info = p.getJointInfo(robot, i)
        joint_name = joint_info[1].decode('utf-8')
        joint_type = joint_info[2]
        print(f"Joint {i}: {joint_name} (type: {joint_type})")

print("\n--- Creating GUI Sliders ---\n")

# Create PyBullet GUI sliders
step_length_id = p.addUserDebugParameter("Step Length", -0.10, 0.10, 0.00)
yaw_rate_id = p.addUserDebugParameter("Yaw Rate", -0.30, 0.30, 0.00)
lateral_fraction_id = p.addUserDebugParameter("Lateral Fraction", -0.10, 0.10, 0.00)
clearance_height_id = p.addUserDebugParameter("Clearance Height", 0.02, 0.12, 0.05)

print("Sliders created:")
print("  - Step Length: -0.10 to 0.10 (default 0.00)")
print("  - Yaw Rate: -0.30 to 0.30 (default 0.00)")
print("  - Lateral Fraction: -0.10 to 0.10 (default 0.00)")
print("  - Clearance Height: 0.02 to 0.12 (default 0.05)")

print("\n--- Simulation running ---\n")

# Setup CSV logging
log_file = "gait_log.csv"
log_headers = [
    "time",
    "front_left_hip",
    "front_left_knee",
    "front_right_hip",
    "front_right_knee",
    "back_left_hip",
    "back_left_knee",
    "back_right_hip",
    "back_right_knee"
]

# Define joint indices for clarity
front_left_hip, front_left_knee = 0, 1
front_right_hip, front_right_knee = 2, 3
back_left_hip, back_left_knee = 4, 5
back_right_hip, back_right_knee = 6, 7

# Gait parameters
hip_base = 0.0
hip_amplitude = 0.05
knee_base = 0.4
knee_amplitude = 0.1
frequency = 2.0  # Slow frequency (Hz)

start_time = time.time()

# Open CSV file and write header
with open(log_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(log_headers)
    
    step_count = 0
    logged_rows = 0
    
    # Main simulation loop
    while p.isConnected():
        # ===== Slider move =====
        step_length = p.readUserDebugParameter(step_length_id)
        yaw_rate = p.readUserDebugParameter(yaw_rate_id)
        lateral_fraction = p.readUserDebugParameter(lateral_fraction_id)
        clearance_height = p.readUserDebugParameter(clearance_height_id)
        
        if robot is not None:
            # ===== Robot move =====
            t = time.time() - start_time
            
            # Compute phase for each diagonal pair with STRONG slider effects
            # Step Length: multiply by 5 for strong hip swing effect
            # Clearance Height: multiply by 3 for strong knee lift effect
            
            # Pair 1: front_left and back_right
            phase1 = (hip_base + hip_amplitude * step_length * 5.0) * math.sin(t * frequency * 2 * math.pi)
            knee1 = knee_base + (knee_amplitude + clearance_height * 3.0) * math.sin(t * frequency * 2 * math.pi)
            
            # Pair 2: front_right and back_left (180 degrees out of phase)
            phase2 = (hip_base + hip_amplitude * step_length * 5.0) * math.sin(t * frequency * 2 * math.pi + math.pi)
            knee2 = knee_base + (knee_amplitude + clearance_height * 3.0) * math.sin(t * frequency * 2 * math.pi + math.pi)
            
            # Add yaw and lateral components with stronger scaling
            # Yaw Rate: multiply by 0.3 for clearer left-right difference
            # Lateral Fraction: multiply by 0.2 for visible side pair movement
            yaw_effect_1 = yaw_rate * 0.3
            yaw_effect_2 = -yaw_rate * 0.3  # Opposite direction for pair 2
            
            # Front left and back right (diagonal pair 1)
            p.setJointMotorControl2(robot, front_left_hip, p.POSITION_CONTROL, targetPosition=phase1 + yaw_effect_1 + lateral_fraction * 0.2, force=5.0)
            p.setJointMotorControl2(robot, front_left_knee, p.POSITION_CONTROL, targetPosition=knee1, force=5.0)
            p.setJointMotorControl2(robot, back_right_hip, p.POSITION_CONTROL, targetPosition=phase1 + yaw_effect_1 + lateral_fraction * 0.2, force=5.0)
            p.setJointMotorControl2(robot, back_right_knee, p.POSITION_CONTROL, targetPosition=knee1, force=5.0)
            
            # Front right and back left (diagonal pair 2, 180 degrees out of phase)
            p.setJointMotorControl2(robot, front_right_hip, p.POSITION_CONTROL, targetPosition=phase2 + yaw_effect_2 - lateral_fraction * 0.2, force=5.0)
            p.setJointMotorControl2(robot, front_right_knee, p.POSITION_CONTROL, targetPosition=knee2, force=5.0)
            p.setJointMotorControl2(robot, back_left_hip, p.POSITION_CONTROL, targetPosition=phase2 + yaw_effect_2 - lateral_fraction * 0.2, force=5.0)
            p.setJointMotorControl2(robot, back_left_knee, p.POSITION_CONTROL, targetPosition=knee2, force=5.0)
            
            # ===== Data save =====
            # Log every 10 simulation steps
            if step_count % 10 == 0:
                t = time.time() - start_time
                
                # Get all 8 joint angles
                joint_angles = [
                    p.getJointState(robot, 0)[0],  # front_left_hip
                    p.getJointState(robot, 1)[0],  # front_left_knee
                    p.getJointState(robot, 2)[0],  # front_right_hip
                    p.getJointState(robot, 3)[0],  # front_right_knee
                    p.getJointState(robot, 4)[0],  # back_left_hip
                    p.getJointState(robot, 5)[0],  # back_left_knee
                    p.getJointState(robot, 6)[0],  # back_right_hip
                    p.getJointState(robot, 7)[0],  # back_right_knee
                ]
                
                # Log row: time + 8 joint angles
                log_row = [t] + joint_angles
                writer.writerow(log_row)
                logged_rows += 1
                
                # Print every 10 logged rows
                if logged_rows % 10 == 0:
                    print("angle row written")
                
                # Flush every 20 logged rows
                if logged_rows % 20 == 0:
                    f.flush()
            
            step_count += 1
        
        p.stepSimulation()
        time.sleep(1.0 / 240.0)  # 240 Hz simulation step

p.disconnect()
print(f"\nLogging complete. Data saved to {log_file}")
