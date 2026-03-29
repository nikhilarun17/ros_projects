#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import math
class DrawD(Node):
    def __init__(self):
        super().__init__("ddrawing")
        self.time_instance=0.1
        self.timer = self.create_timer(self.time_instance, self.Ddrawer_callback)
        self.linear_y = 1.0
        self.radius = 4.0
        self.cmd_vel_publisher = self.create_publisher(Twist,"turtle1/cmd_vel",10)
        self.finished= False
        self.started = False  
    def Ddrawer_callback(self):

        if not self.started:
            self.time = self.get_clock().now().nanoseconds/1e9
            self.started = True
            return

        msg = Twist()
        actual_radius = self.radius / 2
        angular_vel = self.linear_y / actual_radius
        turn_angular_vel = math.pi / 2
        face_up_duration = (math.pi/2) / turn_angular_vel
        straight_duration = self.radius / self.linear_y
        turn_duration = (math.pi/2) / (turn_angular_vel)
        semi_duration = math.pi / angular_vel
        final_turn = math.pi/ turn_angular_vel
        elapsed = self.get_clock().now().nanoseconds/1e9 - self.time
        if elapsed <= face_up_duration:
            msg.angular.z = turn_angular_vel
        elif elapsed <= face_up_duration + straight_duration: 
            msg.linear.x = self.linear_y
            msg.angular.z = 0.0
        elif elapsed <= face_up_duration + straight_duration + turn_duration:
            msg.angular.z = -turn_angular_vel
        elif elapsed <= face_up_duration + straight_duration + turn_duration + semi_duration:
            msg.linear.x = self.linear_y
            msg.angular.z = -angular_vel
        elif elapsed <= face_up_duration + straight_duration + turn_duration + semi_duration+ final_turn:
            msg.angular.z = -turn_angular_vel
            msg.linear.x =0.0
        else:
            msg.linear.x = 0.0
            msg.angular.z = 0.0
        self.cmd_vel_publisher.publish(msg)
def main(args=None):
    rclpy.init()
    node = DrawD()
    rclpy.spin(node)
    rclpy.shutdown()
