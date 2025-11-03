#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from aruco_msgs.msg import MarkerArray
from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster


class ArucoTFBroadcaster(Node):
    def __init__(self):
        super().__init__('aruco_tf_broadcaster')

        # Cria o broadcaster TF
        self.tf_broadcaster = TransformBroadcaster(self)

        # Parâmetro para prefixar o nome dos frames
        self.declare_parameter('frame_prefix', 'aruco_marker_')
        self.frame_prefix = self.get_parameter('frame_prefix').get_parameter_value().string_value

        # Assina o tópico de marcadores
        self.subscription = self.create_subscription(
            MarkerArray,
            '/marker_publisher/markers',
            self.marker_callback,
            10
        )

        self.get_logger().info('Aruco TF Broadcaster iniciado.')

    def marker_callback(self, msg: MarkerArray):
        for marker in msg.markers:
            t = TransformStamped()
            t.header.stamp = msg.header.stamp
            t.header.frame_id = marker.header.frame_id
            t.child_frame_id = f"{self.frame_prefix}{marker.id}"

            t.transform.translation.x = marker.pose.pose.position.x
            t.transform.translation.y = marker.pose.pose.position.y
            t.transform.translation.z = marker.pose.pose.position.z
            t.transform.rotation = marker.pose.pose.orientation

            # Envia a transformação ao /tf
            self.tf_broadcaster.sendTransform(t)

        self.get_logger().debug(f'Publicado {len(msg.markers)} marcadores no /tf')


def main(args=None):
    rclpy.init(args=args)
    node = ArucoTFBroadcaster()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
