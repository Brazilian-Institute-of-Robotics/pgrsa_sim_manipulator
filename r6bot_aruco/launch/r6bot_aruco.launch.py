from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    aruco_node = Node(
        package='aruco_ros',
        executable='marker_publisher',
        name='aruco_marker_publisher',
        output='screen',
        remappings=[
            ('/camera_info', '/camera/camera_info'),
            ('/image', '/camera/image'),
        ],
        parameters=[
            {'marker_size': 0.2},
            {'camera_frame': 'camera_rgb_optical_frame'},
            {'reference_frame': 'tool0'},
        ]
    )

    tf_broadcaster_node = Node(
        package='r6bot_control',
        executable='tf_aruco_broadcaster.py',
        name='tf_aruco_broadcaster',
        output='screen'
    )

    return LaunchDescription([
        aruco_node,
        tf_broadcaster_node,
    ])
