import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, ExecuteProcess, RegisterEventHandler
from launch.event_handlers import OnProcessExit
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, Command
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from ament_index_python.packages import get_package_share_directory
from launch.actions import SetEnvironmentVariable


def generate_launch_description():
    pkg_share = get_package_share_directory('myrobot_description')
    pkg_parent_share = os.path.dirname(pkg_share)
    gz_ros_share = get_package_share_directory('ros_gz_sim')

    # Fix for Gazebo to find meshes
    set_env = SetEnvironmentVariable(
        name='GZ_SIM_RESOURCE_PATH',
        value=pkg_parent_share
    )

    # Force Gazebo to use the workspace's compiled gz_ros2_control plugin
    set_plugin_path = SetEnvironmentVariable(
        name='GZ_SIM_SYSTEM_PLUGIN_PATH',
        value='/home/tejas-raut/urdf_ws/install/gz_ros2_control/lib'
    )

    # Paths
    xacro_path = os.path.join(pkg_share, 'urdf', 'myrobot.xacro')
    gz_launch_path = os.path.join(gz_ros_share, 'launch', 'gz_sim.launch.py')
    controller_config = os.path.join(pkg_share, 'config', 'diff_drive_controller.yaml')
    default_world_path = os.path.join(pkg_share, 'worlds', 'empty.sdf')

    # Robot description from xacro
    robot_description = ParameterValue(
        Command(['xacro ', xacro_path]),
        value_type=str
    )

    # World argument
    world_arg = DeclareLaunchArgument(
        'world',
        default_value=default_world_path,
        description='World to load (full path to .sdf file)'
    )

    # Launch Gazebo Sim
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(gz_launch_path),
        launch_arguments={'gz_args': ['-r -v 4 ', LaunchConfiguration('world')]}.items(),
    )

    # Copy yaml to /tmp/diff_drive.yaml to bypass ROS 2 Jazzy parsing bug regarding the substring 'robot_description'
    copy_yaml = ExecuteProcess(
        cmd=['cp', controller_config, '/tmp/diff_drive.yaml'],
        output='screen'
    )

    # Robot state publisher
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': robot_description, 'use_sim_time': True}],
        output='screen'
    )

    # Spawn robot in Gazebo
    spawn_robot = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-name', 'myrobot',
            '-topic', '/robot_description',
            '-z', '0.05',
        ],
        output='screen'
    )

    # Spawn controllers natively without --param-file workaround
    joint_state_broadcaster_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['joint_state_broadcaster'],
        output='screen'
    )

    diff_drive_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['diff_drive_controller'],
        output='screen'
    )

    # Bridge: Gazebo clock -> ROS
    gz_bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=['/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock'],
        output='screen'
    )

    # Chain: spawn -> joint_state_broadcaster -> diff_drive_controller
    spawn_then_jsb = RegisterEventHandler(
        event_handler=OnProcessExit(
            target_action=spawn_robot,
            on_exit=[joint_state_broadcaster_spawner],
        )
    )

    jsb_then_ddc = RegisterEventHandler(
        event_handler=OnProcessExit(
            target_action=joint_state_broadcaster_spawner,
            on_exit=[diff_drive_spawner],
        )
    )

    return LaunchDescription([
        set_env,
        set_plugin_path,
        copy_yaml,
        world_arg,
        gazebo,
        robot_state_publisher,
        spawn_robot,
        gz_bridge,
        spawn_then_jsb,
        jsb_then_ddc,
    ])
