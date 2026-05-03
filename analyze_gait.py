import pandas as pd
import matplotlib.pyplot as plt

# Load the gait log file
df = pd.read_csv('gait_log.csv')

print("=== Gait Log Analysis ===\n")

# Look at the first 5 rows
print("First 5 rows of data:")
print(df.head())
print()

# Basic statistics
print("Data shape:", df.shape)
print()

# Calculate averages for slider parameters
print("Average slider values:")
print(f"  Step Length: {df['step_length'].mean():.4f}")
print(f"  Yaw Rate: {df['yaw_rate'].mean():.4f}")
print(f"  Lateral Fraction: {df['lateral_fraction'].mean():.4f}")
print(f"  Clearance Height: {df['clearance_height'].mean():.4f}")
print()

# Robot base position statistics
print("Base position statistics:")
print(f"  X range: {df['base_x'].min():.4f} to {df['base_x'].max():.4f}")
print(f"  Y range: {df['base_y'].min():.4f} to {df['base_y'].max():.4f}")
print(f"  Z range: {df['base_z'].min():.4f} to {df['base_z'].max():.4f}")
print()

# Orientation statistics
print("Orientation statistics:")
print(f"  Roll range: {df['roll'].min():.4f} to {df['roll'].max():.4f}")
print(f"  Pitch range: {df['pitch'].min():.4f} to {df['pitch'].max():.4f}")
print(f"  Yaw range: {df['yaw'].min():.4f} to {df['yaw'].max():.4f}")
print()

# Joint angle statistics
print("Joint angle ranges:")
for i in range(8):
    col_name = f'joint_{i}'
    if col_name in df.columns:
        print(f"  Joint {i}: {df[col_name].min():.4f} to {df[col_name].max():.4f}")
print()

# Create visualization
fig, axes = plt.subplots(2, 2, figsize=(12, 8))

# Plot 1: Base position over time
axes[0, 0].plot(df['time'], df['base_x'], label='X', alpha=0.7)
axes[0, 0].plot(df['time'], df['base_y'], label='Y', alpha=0.7)
axes[0, 0].plot(df['time'], df['base_z'], label='Z', alpha=0.7)
axes[0, 0].set_xlabel('Time (s)')
axes[0, 0].set_ylabel('Position (m)')
axes[0, 0].set_title('Base Position Over Time')
axes[0, 0].legend()
axes[0, 0].grid(True, alpha=0.3)

# Plot 2: Orientation over time
axes[0, 1].plot(df['time'], df['roll'], label='Roll', alpha=0.7)
axes[0, 1].plot(df['time'], df['pitch'], label='Pitch', alpha=0.7)
axes[0, 1].plot(df['time'], df['yaw'], label='Yaw', alpha=0.7)
axes[0, 1].set_xlabel('Time (s)')
axes[0, 1].set_ylabel('Angle (rad)')
axes[0, 1].set_title('Base Orientation Over Time')
axes[0, 1].legend()
axes[0, 1].grid(True, alpha=0.3)

# Plot 3: Joint angles (hips)
axes[1, 0].plot(df['time'], df['joint_0'], label='Front Left Hip', alpha=0.7)
axes[1, 0].plot(df['time'], df['joint_2'], label='Front Right Hip', alpha=0.7)
axes[1, 0].plot(df['time'], df['joint_4'], label='Back Left Hip', alpha=0.7)
axes[1, 0].plot(df['time'], df['joint_6'], label='Back Right Hip', alpha=0.7)
axes[1, 0].set_xlabel('Time (s)')
axes[1, 0].set_ylabel('Angle (rad)')
axes[1, 0].set_title('Hip Joint Angles')
axes[1, 0].legend()
axes[1, 0].grid(True, alpha=0.3)

# Plot 4: Joint angles (knees)
axes[1, 1].plot(df['time'], df['joint_1'], label='Front Left Knee', alpha=0.7)
axes[1, 1].plot(df['time'], df['joint_3'], label='Front Right Knee', alpha=0.7)
axes[1, 1].plot(df['time'], df['joint_5'], label='Back Left Knee', alpha=0.7)
axes[1, 1].plot(df['time'], df['joint_7'], label='Back Right Knee', alpha=0.7)
axes[1, 1].set_xlabel('Time (s)')
axes[1, 1].set_ylabel('Angle (rad)')
axes[1, 1].set_title('Knee Joint Angles')
axes[1, 1].legend()
axes[1, 1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('gait_analysis.png', dpi=150)
print("Plot saved to: gait_analysis.png")
plt.show()
