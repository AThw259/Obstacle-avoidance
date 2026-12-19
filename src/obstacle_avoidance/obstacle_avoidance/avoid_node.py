import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan


class SimpleNode(Node):
    def __init__(self):
        super().__init__('avoid')

        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)

        self.sub = self.create_subscription(LaserScan, '/scan', self.scan_callback, 10)

        self.timer = self.create_timer(1.0, self.move)

        self.front = 10

    def move(self):
        msg = Twist()
        if self.front < 0.5:
            msg.linear.x = 0.0
            msg.angular.z = 0.5
        else:
            msg.linear.x = 0.2
        self.pub.publish(msg)

    def scan_callback(self, msg):
        self.front = msg.ranges[0]
        self.get_logger().info(f'Front distance: {self.front}')


def main(args=None):
    rclpy.init(args=args)
    node = SimpleNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()