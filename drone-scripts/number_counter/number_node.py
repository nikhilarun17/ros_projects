#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int64
import time

class Numnode(Node):
    def __init__(self):
        super().__init__("Numnode")
        self.n = 1
        self.publishing_num = self.create_publisher(Int64,'/number', 10)
        self.subscriber_count = self.create_subscription(Int64,'/count',self.subscribee,10)
        self.timer = self.create_timer(0.5, self.timer_callback)

    def timer_callback(self):
        msg = Int64()
        msg.data = self.n
        self.publishing_num.publish(msg)
        self.timer.cancel()
    
    def subscribee(self, msg:Int64):
        time.sleep(1)
        sending = Int64()
        if msg.data < self.n:
            sending.data = self.n
        if msg.data == self.n:
            sending.data=self.n+1
            self.n = self.n +1
        self.publishing_num.publish(sending)
        self.get_logger().info("Num sent is {}; Count recieved is {}".format(sending.data, msg.data))


def main(args=None):
    rclpy.init(args=args)
    node = Numnode()
    rclpy.spin(node)
    rclpy.shutdown()
