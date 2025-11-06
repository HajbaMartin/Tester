import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu
from std_msgs.msg import Float32


class ImuNode(Node):
    def __init__(self):
        super().__init__('imu_node')
        self.get_logger().info("A node elindult: imu_node")

        
        self.subscription = self.create_subscription(
            Imu,
            '/imu',
            self.imu_callback,
            10
        )

        #x tengely gyorsulas
        self.publisher = self.create_publisher(Float32, '/imu_x_accel', 10)

    def imu_callback(self, msg: Imu):
        x_accel = msg.linear_acceleration.x
        out_msg = Float32()
        out_msg.data = float(x_accel)
        self.publisher.publish(out_msg)


def main(args=None):
    rclpy.init(args=args)
    node = ImuNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
