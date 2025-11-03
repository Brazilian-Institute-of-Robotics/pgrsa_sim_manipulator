import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.substitutions import Command
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    r6bot_description_pkg = FindPackageShare("r6bot_description").find("r6bot_description")
    r6bot_control_pkg = FindPackageShare("r6bot_control").find("r6bot_control")
    ros_gz_sim_pkg = FindPackageShare("ros_gz_sim").find("ros_gz_sim")
  
    r6bot_model = os.path.join(r6bot_description_pkg, "urdf", "mobile_r6bot.urdf.xacro")
    robot_description = {"robot_description": Command(["xacro ", r6bot_model])}

    gazebo = IncludeLaunchDescription(
        os.path.join(ros_gz_sim_pkg, "launch", "gz_sim.launch.py"),
        launch_arguments=[("gz_args", " -r -v 3 empty.sdf")],
    )

    r6bot_control = IncludeLaunchDescription(
        os.path.join(r6bot_control_pkg, "launch", "r6bot_control.launch.py")
    )

    gz_spawn_entity = Node(
        package="ros_gz_sim",
        executable="create",
        output="screen",
        arguments=[
            "-topic",
            "/robot_description",
            "-name",
            "mobile_r6bot",
            "-allow_renaming",
            "true",
            "-z",
            "0.5",
        ],
    )

    gazebo_bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        arguments=[
            "/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock",
            "/camera/image@sensor_msgs/msg/Image@gz.msgs.Image",
            "/camera/camera_info@sensor_msgs/msg/CameraInfo@gz.msgs.CameraInfo",
            "/cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist",
            "/joint_states@sensor_msgs/msg/JointState@gz.msgs.Model",
            "/odom@nav_msgs/msg/Odometry@gz.msgs.Odometry",
            "/tf@tf2_msgs/msg/TFMessage[gz.msgs.Pose_V",
        ],
        output="screen",
    )

    robot_state_publisher_node = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        output="both",
        parameters=[robot_description],
    )

    return LaunchDescription([
        gazebo,
        gz_spawn_entity,
        gazebo_bridge,
        robot_state_publisher_node,
        r6bot_control,
    ])
