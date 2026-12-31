# hex_ros_urdf_trigger_a

A dual ROS1/ROS2 URDF package for the Trigger A robot model.

## Structure

```
hex_ros_urdf_trigger_a/
├── CMakeLists.txt            # Auto-detect ROS version, install assets
├── package.xml               # Dual ROS1/ROS2 dependencies
├── config/
│   ├── ros1/
│   │   ├── display.rviz      # RViz1 configuration for display.launch
│   │   └── rviz.rviz         # RViz1 configuration for rviz.launch
│   └── ros2/
│       ├── display.rviz      # RViz2 configuration for display.launch.py
│       └── rviz.rviz         # RViz2 configuration for rviz.launch.py
├── launch/
│   ├── ros1/
│   │   ├── display.launch    # Visualize robot in RViz
│   │   └── rviz.launch       # Model display for chassis nodes (rviz:=true)
│   └── ros2/
│       ├── display.launch.py # Visualize robot in RViz2
│       └── rviz.launch.py    # Model display for chassis nodes (rviz:=true)
├── meshes/                   # Trigger A DAE mesh assets
├── urdf/
│   └── model.urdf            # Trigger A URDF description
└── README.md
```

## Usage

### ROS1

```bash
# Display in RViz
roslaunch hex_ros_urdf_trigger_a display.launch
```

### ROS2

```bash
# Display in RViz2
ros2 launch hex_ros_urdf_trigger_a display.launch.py
```

## Robot Model

The package models the Trigger A robot with a base and three continuous joints:

| Link | Type | Description |
|------|------|-------------|
| base_link | fixed | Main body |
| link_1 ~ link_3 | actuated | Trigger links driven by continuous joints |

Each moving link includes 16 spherical caster links with continuous joints tangent to the wheel circumference for visual and collision modeling.
