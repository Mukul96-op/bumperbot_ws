import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SimplePublisherNode(Node):
    def __init__(self):
        super().__init__("Simple_Publisher")

        self.pub_ = self.create_publisher(String, "Chapter",10)

        self.counter_ = 0
        self.freq_ = 1.0

        self.get_logger().info("Publishing at %d " % self.freq_)
        self.timer_ = self.create_timer(self.freq_, self.timerCallback)

    def timerCallback(self):
        msg = String()
        msg.data = "Hello ros2 - counter %d" % self.counter_ 

        self.pub_.publish(msg)
        self.counter_ +=1

def main():
    rclpy.init()
    simple_publisher = SimplePublisherNode()
    rclpy.spin(simple_publisher)
    simple_publisher.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()


