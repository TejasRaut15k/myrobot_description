# MyRobot Description - Version 3 (Gazebo Simulation)

URDF description package for a differential-drive robot with lidar, ported to **ROS 2 Jazzy**. Recently updated to include a fully functional Gazebo Harmonic simulation environment with properly aligned kinematics, collision primitives, and a diff-drive teleop controller script.

## Robot Preview

![MyRobot in RViz2](images/rviz2_preview.png)

### Simulation Demo
https://github.com/user-attachments/assets/demo.webm
*(Note: Replace with standard markdown link internally referencing `images/demo.webm` below for direct Repo playback)*

![Gazebo Demo](images/demo.webm)


## Package Structure

```
myrobot_description/
├── config/
│   └── diff_drive_controller.yaml  # ros2_control configuration
├── launch/
│   ├── display.launch.py           # ROS 2 launch file for RViz2
│   └── gazebo.launch.py            # ROS 2 launch file for Gazebo simulation
├── meshes/                         # STL mesh files
│   └── ...
├── rviz/
│   └── urdf.rviz                   # RViz2 config
├── urdf/
│   ├── myrobot.xacro               # Main robot description (fixed origin/axes)
│   ├── materials.xacro             # Material definitions
│   ├── myrobot.trans               # Transmission definitions
│   └── myrobot.gazebo              # Gazebo plugin & materials config
├── worlds/
│   └── empty.sdf                   # Custom lightweight Gazebo world
├── images/
│   ├── demo.webm                   # Video demonstrating motion
│   └── rviz2_preview.png           # Preview screenshot
└── arrow_teleop.py                 # (In workspace root) Custom teleop script
```

## Prerequisites

- ROS 2 Jazzy
- Gazebo Harmonic
- Required ROS packages:
  ```bash
  sudo apt install ros-jazzy-xacro ros-jazzy-robot-state-publisher \
    ros-jazzy-joint-state-publisher-gui ros-jazzy-rviz2 \
    ros-jazzy-ros-gz ros-jazzy-gz-ros2-control \
    ros-jazzy-ros2-control ros-jazzy-ros2-controllers
  ```

## Build & Launch Gazebo

```bash
# Create workspace and clone
mkdir -p ~/urdf_ws/src && cd ~/urdf_ws/src
git clone -b Version3 https://github.com/TejasRaut15k/myrobot_description.git

# Build
cd ~/urdf_ws
source /opt/ros/jazzy/setup.bash
colcon build --packages-select myrobot_description

# Launch in Gazebo Simulation
source install/setup.bash
ros2 launch myrobot_description gazebo.launch.py
```

## How to Control the Robot

To manually control the robot using your **Arrow Keys**, you can use the built-in diff-drive controller configured for `TwistStamped`.

In a **new** terminal:
```bash
cd ~/urdf_ws
source /opt/ros/jazzy/setup.bash

# Run the standard teleop with stamped parameters
ros2 run teleop_twist_keyboard teleop_twist_keyboard --ros-args -p stamped:=true -p frame_id:=base_link -r cmd_vel:=/diff_drive_controller/cmd_vel
```
**(Alternatively, use the custom `arrow_teleop.py` script provided locally during development).**

## Recent Fixes
* **Kinematics & Tipping:** Added Z parameter offsets to correct the mesh-to-ground level collisions, fixing a bug where the robot tipped backward due to CAD generation.
* **Axles & Direction:** Set wheel joint `axis` correctly to `0 1 0` for standard rotational alignment with differential drive controllers, fixing standard teleop going straight when turning right.
* **Collision Performance:** Converted all mesh collision geometries into simple primitives (box, cylinders) so that `gz-sim`'s DART physics engine can properly simulate the robot without falling through the floor.
* **Gazebo Worlds:** Added a robust lightweight local `empty.sdf` environment to avoid Ignition Fuel download hanging issues.

## Repository Branches / Versions

To keep each step of the robot's development distinct, this repository is organized into specific branches instead of putting everything into one place. This makes it easier to learn from!

| Branch | Description |
|--------|-------------|
| `master` | **Version 1**: The original base URDF exported directly from CAD into ROS 1 formats. |
| `ros2-jazzy` | **Version 2**: The URDF ported to ROS 2 Jazzy, specifically organized for pure visualization inside **RViz2**. |
| `Version3` | **Version 3 (ACTIVE)**: The advanced configuration that includes fully working **Gazebo Simulation**, collision shapes, and `ros2_control` hardware interfaces.
