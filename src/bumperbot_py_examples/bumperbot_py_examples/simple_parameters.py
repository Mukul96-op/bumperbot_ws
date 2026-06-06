import rclpy
from rclpy.node import Node
from rcl_interfaces.msg import SetParametersResult
from rclpy.parameter import Parameter

class SimpleParametersNode(Node):
    def __init__(self):
        super().__init__("simple_parameters")

        self.declare_parameter("simple_int_param",28)
        self.declare_parameter("simple_str_param","Mukul")
        
        self.add_on_set_parameters_callback(self.paramChangeCallback)
    
    def paramChangeCallback(self,params):
        result = SetParametersResult()
        
        for param in params:
            if param.name == 'simple_int_param' and param.type_ == Parameter.Type.INTEGER:
                self.get_logger().info("Param simple_int_param changed. New value is %d " % param.value)
                result.successful = True
            
            if param.name == 'simple_str_param' and param.type_ == Parameter.Type.STRING:
                self.get_logger().info("Param simple_str_param changed. New value is %s " % param.value)
                result.successful = True

        return result


def main():
    rclpy.init()
    simpleParameters = SimpleParametersNode()
    rclpy.spin(simpleParameters)
    simpleParameters.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
