import rclpy
from rclpy.node import Node
from std_msgs.msg import Int64MultiArray

class DirectionSubscriber(Node):
    def __init__(self):
        super().__init__('get_dir')
        self.sub = self.create_subscription(Int64MultiArray, '/location',self.subscriber_msg,10)

    def subscriber_msg(self,msg):
        loc = msg.data
        print(loc)

def main():
    rclpy.init()
    node = DirectionSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()