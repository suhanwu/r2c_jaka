from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    robot_ip = LaunchConfiguration('robot_ip')
    robot_id = LaunchConfiguration('robot_id')
    topic_name = LaunchConfiguration('topic_name')

    return LaunchDescription([
        DeclareLaunchArgument(
            'robot_ip',
            default_value='192.168.2.222',
            description='JAKA robot controller IP address',
        ),
        DeclareLaunchArgument(
            'robot_id',
            default_value='0',
            description='JAKA robot_id argument used by SDK APIs',
        ),
        DeclareLaunchArgument(
            'topic_name',
            default_value='robot_command_servo_j',
            description='JointState topic for incoming servo_j commands',
        ),
        Node(
            package='jaka_joint_control',
            executable='jaka_joint_control_node.py',
            name='jaka_joint_control',
            output='screen',
            parameters=[{
                'robot_ip': robot_ip,
                'robot_id': robot_id,
                'topic_name': topic_name,
            }],
        ),
    ])
