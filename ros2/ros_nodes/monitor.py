"""Stage C: add a monitor without modifying or restarting the controller."""
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray

class Monitor(Node):
    def __init__(self):
        super().__init__("sensor_monitor")
        self.total = 0
        self.latest = []
        self.create_subscription(Float32MultiArray, "/proximity", self.on_sensor, 10)
        self.create_timer(2.0, self.report)

    def on_sensor(self, msg):
        self.total += 1
        self.latest = list(msg.data)

    def report(self):
        if self.latest:
            nearest = max(self.latest)  # Larger raw reading = nearer reflector
            self.get_logger().info(f"received={self.total} sensor_messages; peak_IR={nearest:.1f}")


def main():
    rclpy.init()
    node = Monitor()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == "__main__":
    main()
