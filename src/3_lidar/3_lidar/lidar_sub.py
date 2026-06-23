import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import TwistStamped,Twist

class LaserScanSubscriber(Node):

    def __init__(self):
        super().__init__('laser_subscriber')
        # Subscribes to the '/scan' topic (change if your lidar uses a different name)
        self.subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning
        
        self.cmd_vel_pub = self.create_publisher(
            TwistStamped,
            '/cmd_vel',
            10
        )
        
        self.THRESHOLD_DISTANCE = 0.5 

    def listener_callback(self, msg):
        twist_stamp = TwistStamped()
        twist_stamp.header.stamp = self.get_clock().now().to_msg() # 현재 ROS 2 시간 주입
        twist_stamp.header.frame_id = 'base_link' 
        
        mid_index = len(msg.ranges) // 2
        # front_ranges = msg.ranges[mid_index - 15 : mid_index + 15]
               
        # valid_ranges = [r for r in front_ranges if msg.range_min <= r <= msg.range_max]
        
        # if not valid_ranges:
        #     return

        # min_distance = min(valid_ranges)
        
        min_distance = msg.ranges[0]
        
        self.get_logger().info(f'Distance to object in front: {min_distance:.2f} meters')

        # 4. 거리 비교 및 제어 로직 적용
        if min_distance < self.THRESHOLD_DISTANCE:
            print("Stop")
            # 임곗값 미만: 전진 속도(linear)는 0, 회전 속도(angular)만 부여
            twist_stamp.twist.linear.x = 0.0
            twist_stamp.twist.angular.z = 0.  # 0.5 rad/s 속도로 제자리 회전
            self.get_logger().warn(f'장애물 감지! 거리: {min_distance:.2f}m -> 회전 중...')
        else:
            print("Go")
            # 안전함: 앞으로 전진
            twist_stamp.twist.linear.x = 0.2 # 0.2 m/s 속도로 전진
            twist_stamp.twist.angular.z = 0.0

        # 속도 명령 발행
        self.cmd_vel_pub.publish(twist_stamp)
        
def main(args=None):
    rclpy.init(args=args)
    laser_subscriber = LaserScanSubscriber()
    rclpy.spin(laser_subscriber)
    laser_subscriber.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
