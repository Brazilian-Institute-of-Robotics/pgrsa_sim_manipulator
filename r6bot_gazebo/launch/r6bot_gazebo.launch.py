import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.substitutions import Command
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    r6bot_gazebo_pkg = FindPackageShare("r6bot_gazebo").find("r6bot_gazebo")
    r6bot_description_pkg = FindPackageShare("r6bot_description").find("r6bot_description")
    r6bot_control_pkg = FindPackageShare("r6bot_control").find("r6bot_control")
    ros_gz_sim_pkg = FindPackageShare("ros_gz_sim").find("ros_gz_sim")
  
    r6bot_model = os.path.join(r6bot_description_pkg, "urdf", "fixed_r6bot.urdf.xacro")
    robot_description = {"robot_description": Command(["xacro ", r6bot_model])}

    gazebo = IncludeLaunchDescription(
        os.path.join(ros_gz_sim_pkg, "launch", "gz_sim.launch.py"),
        launch_arguments=[("gz_args", " -r -v 3 empty.sdf")],
    )

    gz_spawn_entity = Node(
        package="ros_gz_sim",
        executable="create",
        output="screen",
        arguments=[
            "-topic",
            "/robot_description",
            "-name",
            "fixed_r6bot",
            "-allow_renaming",
            "true",
        ],
    )

    gz_spawn_aruco_42 = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-name', 'aruco_marker_42',
            '-file', 
            os.path.join(r6bot_gazebo_pkg, "models", "aruco_marker_42", "model.sdf"),
            '-x', '0.0', '-y', '2.5', '-z', '1.0', '-R', '1.5708'
        ],
        output='screen'
    )

    gz_spawn_aruco_123 = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-name', 'aruco_marker_123',
            '-file', 
            os.path.join(r6bot_gazebo_pkg, "models", "aruco_marker_123", "model.sdf"),
            '-x', '-1.0', '-y', '2.0', '-z', '0.5', '-R', '1.5708'
        ],
        output='screen'
    )

    gz_spawn_aruco_205 = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-name', 'aruco_marker_205',
            '-file', 
            os.path.join(r6bot_gazebo_pkg, "models", "aruco_marker_205", "model.sdf"),
            '-x', '1.0', '-y', '2.0', '-z', '0.5', '-R', '1.5708'
        ],
        output='screen'
    )

    gazebo_bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        arguments=[
            "/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock",
            "/camera/image@sensor_msgs/msg/Image@gz.msgs.Image",
            "/camera/camera_info@sensor_msgs/msg/CameraInfo@gz.msgs.CameraInfo",
        ],
        output="screen",
    )

    robot_state_publisher = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        output="both",
        parameters=[robot_description],
    )

    r6bot_control = IncludeLaunchDescription(
        os.path.join(r6bot_control_pkg, "launch", "r6bot_control.launch.py")
    )

    return LaunchDescription([
        gazebo,
        gz_spawn_entity,
        gz_spawn_aruco_42,
        gz_spawn_aruco_123,
        gz_spawn_aruco_205,
        gazebo_bridge,
        robot_state_publisher,
        r6bot_control,
    ])
