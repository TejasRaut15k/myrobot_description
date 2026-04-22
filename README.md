# myrobot_description

ROS package for a simple differential drive robot — designed in **Fusion 360** and exported to **URDF** using the [fusion2urdf](https://github.com/syuntoku14/fusion2urdf) plugin.

**Part 1** of the series: *Fusion 360 to URDF | Simple Diff Drive Robot Modelling | ROS | Mapping | Navigation*

---

## Robot Model

A two-wheeled differential drive robot with a LiDAR sensor mounted on top.

```
         ┌────────┐
         │ LiDAR  │  ← Fixed Joint
         └───┬────┘
         ┌───┴────┐
         │  Base  │  ← base_link
         └─┬────┬─┘
       ┌───┴┐  ┌┴───┐
       │ LW │  │ RW │  ← Revolute Joints
       └────┘  └────┘
```

| Link | Type | Joint |
|------|------|-------|
| `base_link` | Chassis | — |
| `right_wheel_1` | Wheel | Continuous (Revolute) |
| `left_wheel_1` | Wheel | Continuous (Revolute) |
| `lidar_1` | Sensor | Fixed (Rigid) |

---

## Package Structure

```
myrobot_description/
├── urdf/
│   ├── myrobot.xacro          # Robot description
│   ├── myrobot.gazebo         # Gazebo properties & plugins
│   ├── myrobot.trans          # Joint transmissions
│   └── materials.xacro       # Material definitions
├── meshes/
│   ├── base_link.stl
│   ├── left_wheel_1.stl
│   ├── right_wheel_1.stl
│   └── lidar_1.stl
├── launch/
│   ├── display.launch         # RViz visualization
│   ├── gazebo.launch          # Gazebo simulation
│   ├── controller.launch      # Joint controllers
│   ├── controller.yaml        # PID parameters
│   └── urdf.rviz              # RViz config
├── CMakeLists.txt
├── package.xml
└── LICENSE
```

---

## Dependencies

- ROS (Melodic / Noetic)
- `xacro`
- `gazebo_ros`
- `gazebo_ros_control`
- `joint_state_publisher_gui`
- `robot_state_publisher`
- `controller_manager`
- `effort_controllers`

---

## Installation

```bash
cd ~/catkin_ws/src
git clone https://github.com/TejasRaut15k/myrobot_description.git
cd ~/catkin_ws
rosdep install --from-paths src --ignore-src -r -y
catkin_make
source devel/setup.bash
```

---

## Usage

### Visualize in RViz

```bash
roslaunch myrobot_description display.launch
```

### Simulate in Gazebo

```bash
roslaunch myrobot_description gazebo.launch
```

### Launch Controllers

```bash
roslaunch myrobot_description controller.launch
```

---

## Workflow

1. **Design** the robot in Fusion 360 (base, wheels, LiDAR as separate components)
2. **Define joints** — revolute for wheels, rigid for LiDAR
3. **Export** to URDF using the `fusion2urdf` plugin
4. **Visualize** in RViz to verify the model
5. **Simulate** in Gazebo for testing
6. **Next** → Mapping & Navigation (Part 2)

---

## License

MIT License — see [LICENSE](LICENSE) for details.
