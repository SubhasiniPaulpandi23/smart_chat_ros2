import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SmartListener(Node):
    def __init__(self):
        super().__init__('smart_listener')
        self.subscription = self.create_subscription(
            String,
            'chatter',     # topic name
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning
        self.get_logger().info("👂 Smart Listener Node is active and waiting for messages...")

    def listener_callback(self, msg):
        self.get_logger().info(f"📩 I heard: '{msg.data}'")

def main(args=None):
    rclpy.init(args=args)
    node = SmartListener()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info("🛑 Smart Listener stopped manually.")
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
