#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int64

class CountNode(Node):
    def __init__(self):
        super().__init__("counter")
        self.c = 0
        self.publishing_count = self.create_publisher(Int64,'/count',10)
        self.subscibing_num = self.create_subscription(Int64,'/number',self.subscribeee,10)
        self.memnum = 0
    def subscribeee(self, msg:Int64):
        self.c += 1
        countsend = Int64()
        countsend.data = self.c
        self.get_logger().info("Num received is {}; Count sent is {}".format(msg.data, self.c))
        self.publishing_count.publish(countsend)
        if msg.data == self.c:
            self.c = 0
def main(args=None):
    rclpy.init(args=args)
    node = CountNode()
    rclpy.spin(node)
    rclpy.shutdown()

