from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    dual_camera_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution(
                [FindPackageShare('camera_c170'), 'launch', 'dual_c170.launch.py']
            )
        )
    )

    motor_node = Node(
        package='step_motor',
        executable='motor_node',
        output='screen',
    )

    jaka_control_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution(
                [FindPackageShare('jaka_control'), 'launch', 'jaka_control.launch.py']
            )
        )
    )

    return LaunchDescription([
        dual_camera_launch,
        motor_node,
        jaka_control_launch,
    ])
