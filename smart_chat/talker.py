import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SmartTalker(Node):
    def __init__(self):
        super().__init__('smart_talker')
        self.publisher_ = self.create_publisher(String, 'chatter', 10)
        self.count = 0
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.get_logger().info("🤖 Smart Talker Node has started!")

    def timer_callback(self):
        msg = String()
        msg.data = f"Hello ROS2! Count = {self.count}"
        self.publisher_.publish(msg)
        self.get_logger().info(f"📤 Publishing: '{msg.data}'")
        self.count += 1

def main(args=None):
    rclpy.init(args=args)
    node = SmartTalker()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info("🛑 Smart Talker stopped manually.")
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()

