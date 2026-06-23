import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import time

class Listener(Node):
    def __init__(self):
        super().__init__('listener')
        self.subscription_ = self.create_subscription(String,'/demo_topic', self.subscriber_msg, 10)

    def subscriber_msg(self, msg):
        self.get_logger().info(f"Sub : {msg.data}")

def main():
    rclpy.init()
    node = Listener()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()