#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from tf2_ros import Buffer, TransformListener
from geometry_msgs.msg import TransformStamped


class TFListener(Node):
    def __init__(self):
        super().__init__('tf_listener_node')

        # Buffer e listener para o TF2
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

        # Timer para checar a transformada a cada 0.5s
        self.timer = self.create_timer(0.5, self.lookup_transform)

    def lookup_transform(self):
        try:
            # Transformada do frame 'tool0' para 'base_link'
            t: TransformStamped = self.tf_buffer.lookup_transform(
                'base_link',  # frame de referência
                'tool0',      # frame alvo
                rclpy.time.Time()
            )
            self.get_logger().info(
                f"Transformada tool0 -> base_link:\n"
                f"Translacao: x={t.transform.translation.x:.3f}, "
                f"y={t.transform.translation.y:.3f}, "
                f"z={t.transform.translation.z:.3f}\n"
                f"Rotacao (quaternion): x={t.transform.rotation.x:.3f}, "
                f"y={t.transform.rotation.y:.3f}, "
                f"z={t.transform.rotation.z:.3f}, "
                f"w={t.transform.rotation.w:.3f}"
                "\n"
            )
        except Exception as e:
            self.get_logger().warn(f"Transformada não disponível: {e}")


def main(args=None):
    rclpy.init(args=args)
    node = TFListener()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
