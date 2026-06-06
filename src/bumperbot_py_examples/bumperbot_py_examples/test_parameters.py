import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class TestParametersNode(Node):
    def __init__(self):
        super().__init__("test_parameters")

        self.pub_ = self.create_publisher(String,'simple_parameters',10)

        self.counter_ = 0
        self.freq_ = 1.0

        self.get_logger().info("Sending Parameters values per second")
        self.timer_ = self.create_timer(self.freq_,self.ChangeParameterCallback)

    def ChangeParameterCallback(self):
        pass

def main():
    rclpy.init()
    test_parameters = TestParametersNode()
    rclpy.spin(test_parameters)
    test_parameters.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()