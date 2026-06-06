#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray
from geometry_msgs.msg import TwistStamped
import numpy as np

class SimpleControllerNode(Node):
    def __init__(self):
        super().__init__("simple_controller")

        self.declare_parameter("wheel_radius",0.033)
        self.declare_parameter("wheel_separations",0.17)

        self.wheel_radius_ = self.get_parameter("wheel_radius").get_parameter_value().double_value
        self.wheel_separation_ =self.get_parameter("wheel_separations").get_parameter_value().double_value

        self.get_logger().info("Using wheel radius: %f" % self.wheel_radius_)
        self.get_logger().info("Using wheel separation: %f" % self.wheel_separation_)

        self.wheel_cmd_pub_ = self.create_publisher(Float64MultiArray,"/simple_velocity_controller/commands",10)
        self.vel_sub_ = self.create_subscription(TwistStamped,"bumperbot_controller/cmd_vel", self.CallbackVel,10)

        self.speed_conversion_ = np.array([
            [self.wheel_radius_/2 , self.wheel_radius_/2],
            [ self.wheel_radius_/self.wheel_separation_, -self.wheel_radius_/self.wheel_separation_]
            ])
        
        self.get_logger().info("The conversion matrix is %s" % self.speed_conversion_)

    def CallbackVel(self,msg):
        robot_speed = np.array([
            [msg.twist.linear.x],
            [msg.twist.angular.z]
            ])

        wheel_speed = np.matmul(np.linalg.inv(self.speed_conversion_),robot_speed)
        self.get_logger().info("Wheel speed: %s" % wheel_speed)
        wheel_speed_msg_ = Float64MultiArray()
        wheel_speed_msg_.data = [wheel_speed[1,0],wheel_speed[0,0]]

        self.wheel_cmd_pub_.publish(wheel_speed_msg_)


def main():
    rclpy.init()
    simpleController = SimpleControllerNode()
    rclpy.spin(simpleController)
    simpleController.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()