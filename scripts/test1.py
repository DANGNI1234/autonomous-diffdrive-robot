import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan


def scan_callback(scan_msg):
    global Scan
    Scan = scan_msg



rclpy.init()
node = Node('test1')
pub = node.create_publisher(Twist, 'cmd_vel', 10)
sub = node.create_subscription(LaserScan, 'ultrasound', scan_callback, 10)

msg = Twist()
msg.linear.x = 1.0
msg.angular.z = 1.0

Scan = LaserScan()

while True:
    rclpy.spin_once(node, timeout_sec=0.1)
    if len(Scan.ranges) > 0:
        dis = Scan.ranges[0]
    if dis < 1.0:
        msg.linear.x = 0.0
        msg.angular.z = 1.0
        pub.publish(msg)
        print(Scan.ranges)
    else:
        msg.linear.x = 1.0
        msg.angular.z = 0.0
        pub.publish(msg)
        print(Scan.ranges)