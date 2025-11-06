import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from std_msgs.msg import Float32


class ScanNode(Node):
    def __init__(self):
        super().__init__('scan_node')
        self.get_logger().info("A node elindult: scan_node")

        self.subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            10
        )
        
        # Publikálás a feldolgozott adatokról (pl. a legkisebb távolság)
        self.min_pub = self.create_publisher(Float32, '/scan_min_distance', 10)




    def scan_callback(self, msg: LaserScan):
        min_distance = min(msg.ranges)


        out_msg = Float32()
        out_msg.data = float(min_distance)
        self.min_pub.publish(out_msg)


  

def main(args=None):
    rclpy.init(args=args)
    node = ScanNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
