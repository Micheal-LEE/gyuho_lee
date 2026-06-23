import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from std_msgs.msg import Int64MultiArray, MultiArrayDimension

import numpy as np

class DirectionProcessor(Node):
    x = 0
    y = 0
    def __init__(self):
        super().__init__('get_dir')
        self.sub = self.create_subscription(String, '/direction',self.subscriber_msg,10)
        self.pub = self.create_publisher(Int64MultiArray, '/location',10)

    def subscriber_msg(self,msg):

        if msg.data == 'w':
            self.y += 1
        elif msg.data == 's':
            self.y -= 1
        elif msg.data == 'a':
            self.x -= 1
        elif msg.data == 'd':
            self.x += 1
        else:
            print("ERROR")

        self.get_logger().info(f'Sub: {self.x},{self.y}')

        self.publish_msg()

    def publish_msg(self):
        msg = Int64MultiArray()
        np_array = np.array([self.x,self.y])
        print(self.x)
        print(self.y)
        print(np_array)
        msg.data = np_array.tolist()
        self.pub.publish(msg)
        self.get_logger().info(f"Pub : {msg.data}")

    def numpy_to_int64_multi_array(np_array):
        msg = Int64MultiArray()
        # 차원 정보 설정
        for i, size in enumerate(np_array.shape):
            msg.layout.dim.append(MultiArrayDimension(label=f"dim{i}", size=size))
        # 데이터 평탄화 및 리스트 변환
        msg.data = np_array.flatten().tolist()
        return msg

def main():
    rclpy.init()
    node = DirectionProcessor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()