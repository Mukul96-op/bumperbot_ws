import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SimpleSubscriberNode(Node):
    def __init__(self):
        super().__init__("Simple_Subscriber")

        self.subs_ = self.create_subscription(String,"Chapter",self.msgCallback,10)

    def msgCallback(self,msg):
        self.get_logger().info("I heard %s " % msg.data)

def main():
    rclpy.init()
    Simple_subscriber = SimpleSubscriberNode()
    rclpy.spin(Simple_subscriber)
    Simple_subscriber.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()