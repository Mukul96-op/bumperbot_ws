import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose
import math
class SimpleTurtlesimKinematics(Node):
    def __init__(self):
        super().__init__("simple_turtlesim_kinematics")

        self.turtle1_sub_ = self.create_subscription(Pose,"/turtle1/pose",self.turtle1PoseCallback,10)
        self.turtle2_sub_ = self.create_subscription(Pose,"/turtle2/pose",self.turtle2PoseCallback,10)

        self.turtle1_last_pose_= Pose()
        self.turtle2_last_pose_= Pose()


    def turtle1PoseCallback(self,msg):
        self.turtle1_last_pose_ = msg

    def turtle2PoseCallback(self,msg):
        self.turtle2_last_pose_ = msg

        Tx = self.turtle2_last_pose_.x - self.turtle1_last_pose_.x
        Ty = self.turtle2_last_pose_.y - self.turtle1_last_pose_.y

        theta_rad = self.turtle2_last_pose_.theta - self.turtle1_last_pose_.theta
        theta_deg = 180 * theta_rad / 3.14

        self.get_logger().info("""\n
                Translation vector turtle1 -> turtle2 \n
                Tx: %f \n
                Ty: %f \n
                theta (rad): %f \n
                theta (deg): %f \n
                rotation matrix vector turtle1 -> turtle2 \n
                | R11     R22 | : | %f     %f |\n
                | R21     R22 | : | %f     %f |""" % (Tx,Ty, theta_rad, theta_deg, math.cos(theta_rad), -math.sin(theta_rad), math.sin(theta_rad), math.cos(theta_rad)))
        


def main():
    rclpy.init()
    simpleturtlesimkinematics = SimpleTurtlesimKinematics()
    rclpy.spin(simpleturtlesimkinematics)
    simpleturtlesimkinematics.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()