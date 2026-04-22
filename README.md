# MyRobot Description (ROS 2 Jazzy)

URDF description package for a differential-drive robot with lidar, ported to **ROS 2 Jazzy**.

## Robot Preview

![MyRobot in RViz2](images/rviz2_preview.png)

## Package Structure

```
myrobot_description/
├── urdf/
│   ├── myrobot.xacro          # Main robot description
│   ├── materials.xacro        # Material definitions
│   ├── myrobot.trans           # Transmission definitions
│   └── myrobot.gazebo          # Gazebo plugin config
├── meshes/                     # STL mesh files
│   ├── base_link.stl
│   ├── right_wheel_1.stl
│   ├── left_wheel_1.stl
│   └── lidar_1.stl
├── launch/
│   └── display.launch.py      # ROS 2 launch file for RViz2
├── rviz/
│   └── urdf.rviz              # RViz2 config
└── images/
    └── rviz2_preview.png       # Preview screenshot
```

## Robot Links & Joints

| Link | Description |
|------|-------------|
| `base_link` | Main chassis |
| `right_wheel_1` | Right drive wheel |
| `left_wheel_1` | Left drive wheel |
| `lidar_1` | Lidar sensor (fixed to base) |

| Joint | Type | Parent → Child |
|-------|------|----------------|
| Revolute 1 | Continuous | base_link → right_wheel_1 |
| Revolute 2 | Continuous | base_link → left_wheel_1 |
| Rigid 3 | Fixed | base_link → lidar_1 |

## Prerequisites

- ROS 2 Jazzy
- Required packages:
  ```bash
  sudo apt install ros-jazzy-xacro ros-jazzy-robot-state-publisher \
    ros-jazzy-joint-state-publisher-gui ros-jazzy-rviz2
  ```

## Build & Launch

```bash
# Create workspace and clone
mkdir -p ~/urdf_ws/src && cd ~/urdf_ws/src
git clone -b ros2-jazzy https://github.com/TejasRaut15k/myrobot_description.git

# Build
cd ~/urdf_ws
source /opt/ros/jazzy/setup.bash
colcon build --packages-select myrobot_description

# Launch in RViz2
source install/setup.bash
ros2 launch myrobot_description display.launch.py
```

## Branches

| Branch | ROS Version |
|--------|-------------|
| `master` | ROS 1 (Catkin) |
| `ros2-jazzy` | ROS 2 Jazzy (ament_cmake) |
