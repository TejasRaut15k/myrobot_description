# 🤖 myrobot_description

A **ROS (Robot Operating System)** package containing the URDF/Xacro description, 3D meshes, Gazebo simulation configuration, and launch files for a custom differential-drive mobile robot equipped with a LiDAR sensor.

> **Generated with [fusion2urdf](https://github.com/syuntoku14/fusion2urdf)** — exported from Autodesk Fusion 360.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Robot Architecture](#robot-architecture)
- [Package Structure](#package-structure)
- [Dependencies](#dependencies)
- [Installation](#installation)
- [Usage](#usage)
  - [Visualize in RViz](#1-visualize-in-rviz)
  - [Simulate in Gazebo](#2-simulate-in-gazebo)
  - [Launch Controllers](#3-launch-controllers)
- [Configuration](#configuration)
- [License](#license)

---

## Overview

`myrobot_description` provides the complete robot model definition for a **two-wheeled differential-drive robot** with a top-mounted LiDAR sensor. The package includes:

- ✅ Full URDF/Xacro robot description with inertial, visual, and collision properties
- ✅ STL meshes for all links (base, wheels, LiDAR)
- ✅ Gazebo simulation support with material and friction properties
- ✅ ROS Control integration with PID-tuned position controllers
- ✅ Pre-configured RViz visualization setup
- ✅ Ready-to-use launch files for visualization and simulation

---

## Robot Architecture

```
                    ┌──────────┐
                    │ lidar_1  │  (Fixed Joint)
                    └────┬─────┘
                         │
                  ┌──────┴──────┐
                  │  base_link  │  (2.31 kg)
                  └──┬──────┬───┘
                     │      │
              ┌──────┴┐    ┌┴──────┐
              │ left  │    │ right │  (Continuous Revolute Joints)
              │ wheel │    │ wheel │
              └───────┘    └───────┘
```

| Link           | Mass (kg) | Joint Type | Parent    |
|----------------|-----------|------------|-----------|
| `base_link`    | 2.314     | —          | —         |
| `right_wheel_1`| 0.183     | Continuous | base_link |
| `left_wheel_1` | 0.183     | Continuous | base_link |
| `lidar_1`      | 0.108     | Fixed      | base_link |

---

## Package Structure

```
myrobot_description/
├── CMakeLists.txt              # Catkin build configuration
├── package.xml                 # ROS package manifest
├── LICENSE                     # MIT License
├── README.md                   # This file
│
├── urdf/
│   ├── myrobot.xacro           # Main robot description (URDF/Xacro)
│   ├── myrobot.gazebo          # Gazebo-specific properties & plugins
│   ├── myrobot.trans           # Joint transmission definitions
│   └── materials.xacro         # Material/color definitions
│
├── meshes/
│   ├── base_link.stl           # Base chassis mesh
│   ├── left_wheel_1.stl        # Left wheel mesh
│   ├── right_wheel_1.stl       # Right wheel mesh
│   └── lidar_1.stl             # LiDAR sensor mesh
│
└── launch/
    ├── display.launch           # RViz visualization with joint GUI
    ├── gazebo.launch            # Gazebo simulation (empty world)
    ├── controller.launch        # ROS Control joint controllers
    ├── controller.yaml          # PID controller parameters
    └── urdf.rviz                # RViz saved configuration
```

---

## Dependencies

### ROS Packages (required)

| Package | Purpose |
|---------|---------|
| `rospy` | Python ROS client library |
| `xacro` | Xacro macro processor for URDF |
| `gazebo_ros` | Gazebo-ROS integration |
| `gazebo_ros_control` | Gazebo plugin for ROS Control |
| `controller_manager` | ROS Control controller manager |
| `joint_state_publisher_gui` | Interactive joint state publisher |
| `robot_state_publisher` | TF broadcaster from joint states |
| `rviz` | 3D visualization tool |
| `effort_controllers` | Effort-based joint controllers |

### System Requirements

- **ROS**: Melodic / Noetic (recommended)
- **Gazebo**: 9.x / 11.x
- **OS**: Ubuntu 18.04 / 20.04

---

## Installation

### 1. Clone the repository

```bash
cd ~/catkin_ws/src
git clone https://github.com/TejasRaut15k/myrobot_description.git
```

### 2. Install dependencies

```bash
cd ~/catkin_ws
rosdep install --from-paths src --ignore-src -r -y
```

### 3. Build the workspace

```bash
cd ~/catkin_ws
catkin_make
source devel/setup.bash
```

---

## Usage

### 1. Visualize in RViz

Launch the robot model in RViz with an interactive joint state publisher GUI to manually control the wheel joints:

```bash
roslaunch myrobot_description display.launch
```

This will:
- Load the robot URDF into the parameter server
- Open the **Joint State Publisher GUI** for interactive joint control
- Start the **Robot State Publisher** for TF broadcasting
- Launch **RViz** with a pre-configured view

### 2. Simulate in Gazebo

Spawn the robot in a Gazebo empty world simulation:

```bash
roslaunch myrobot_description gazebo.launch
```

This will:
- Launch Gazebo with an empty world (paused)
- Load and spawn the robot model
- Enable the `gazebo_ros_control` plugin

### 3. Launch Controllers

After launching Gazebo, start the joint controllers in a separate terminal:

```bash
roslaunch myrobot_description controller.launch
```

This will:
- Load PID controller parameters from `controller.yaml`
- Spawn position controllers for both wheel joints
- Start the Robot State Publisher with joint state remapping

---

## Configuration

### Controller Parameters (`launch/controller.yaml`)

The wheel joints use **effort-based position controllers** with the following PID gains:

| Parameter | Value |
|-----------|-------|
| **P** (Proportional) | 100.0 |
| **I** (Integral) | 0.01 |
| **D** (Derivative) | 10.0 |
| **Publish Rate** | 50 Hz |

You can tune these values in `launch/controller.yaml` for your specific use case.

### Gazebo Properties

Friction coefficients for all links are configured in `urdf/myrobot.gazebo`:

| Property | Value |
|----------|-------|
| `mu1` | 0.2 |
| `mu2` | 0.2 |
| `selfCollide` | true |

---

## License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  <b>Built with ❤️ using ROS & Fusion 360</b>
</p>
