from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    default_camera0_params = PathJoinSubstitution(
        [FindPackageShare('camera_c170'), 'config', 'camera0_params.yaml']
    )
    default_camera1_params = PathJoinSubstitution(
        [FindPackageShare('camera_c170'), 'config', 'camera1_params.yaml']
    )

    camera0_device = LaunchConfiguration('camera0_device')
    camera1_device = LaunchConfiguration('camera1_device')
    camera0_name = LaunchConfiguration('camera0_name')
    camera1_name = LaunchConfiguration('camera1_name')

    return LaunchDescription([
        DeclareLaunchArgument(
            'camera0_device',
            default_value='/dev/video0',
            description='Video device for the first C170 camera',
        ),
        DeclareLaunchArgument(
            'camera1_device',
            default_value='/dev/video2',
            description='Video device for the second C170 camera',
        ),
        DeclareLaunchArgument(
            'camera0_name',
            default_value='camera_wrist',
            description='Namespace/name of the first camera',
        ),
        DeclareLaunchArgument(
            'camera1_name',
            default_value='camera_top',
            description='Namespace/name of the second camera',
        ),
        DeclareLaunchArgument(
            'camera0_params_file',
            default_value=default_camera0_params,
            description='Parameter file for first camera usb_cam node',
        ),
        DeclareLaunchArgument(
            'camera1_params_file',
            default_value=default_camera1_params,
            description='Parameter file for second camera usb_cam node',
        ),
        Node(
            package='usb_cam',
            executable='usb_cam_node_exe',
            namespace=camera0_name,
            name='usb_cam',
            output='screen',
            parameters=[
                LaunchConfiguration('camera0_params_file'),
                {'video_device': camera0_device},
            ],
        ),
        Node(
            package='usb_cam',
            executable='usb_cam_node_exe',
            namespace=camera1_name,
            name='usb_cam',
            output='screen',
            parameters=[
                LaunchConfiguration('camera1_params_file'),
                {'video_device': camera1_device},
            ],
        ),
    ])
