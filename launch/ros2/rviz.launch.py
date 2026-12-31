from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    urdf_pkg_path = FindPackageShare("hex_ros_urdf_trigger_a")
    rviz_config_path = PathJoinSubstitution(
        [urdf_pkg_path, "config", "ros2", "rviz.rviz"])
    urdf_file_path = PathJoinSubstitution(
        [urdf_pkg_path, "urdf", "model.urdf"])

    use_sim_time_arg = DeclareLaunchArgument(
        name='use_sim_time',
        default_value='false',
        choices=['true', 'false'],
        description='Use simulation clock')

    description_content = ParameterValue(Command(['xacro ', urdf_file_path]),
                                         value_type=str)
    robot_state_node = Node(package='robot_state_publisher',
                            executable='robot_state_publisher',
                            parameters=[{
                                'robot_description': description_content,
                                'use_sim_time': LaunchConfiguration('use_sim_time'),
                            }])

    rviz_node = Node(
        name="rviz2",
        package="rviz2",
        executable="rviz2",
        arguments=["-d", rviz_config_path],
        parameters=[{
            'use_sim_time': LaunchConfiguration('use_sim_time'),
        }])

    launch_description = LaunchDescription([
        use_sim_time_arg,
        robot_state_node,
        rviz_node,
    ])

    return launch_description
