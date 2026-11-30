"""ROS decision node: equivalent to direct_controller.py's rules."""
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray

MAX_SPEED = 6.28
THRESHOLD = 80.0

class Avoid(Node):
    def __init__(self):
        super().__init__("avoid_obstacles")
        self.publisher = self.create_publisher(Float32MultiArray, "/wheel_speeds", 10)
        self.create_subscription(Float32MultiArray, "/proximity", self.on_sensor, 10)

    def on_sensor(self, msg):
        readings = msg.data
        if len(readings) < 8:
            return
        right = any(readings[i] > THRESHOLD for i in (0, 1, 2))
        left = any(readings[i] > THRESHOLD for i in (5, 6, 7))
        l, r = 0.5 * MAX_SPEED, 0.5 * MAX_SPEED
        if left:
            l, r = 0.5 * MAX_SPEED, -0.5 * MAX_SPEED
        elif right:
            l, r = -0.5 * MAX_SPEED, 0.5 * MAX_SPEED
        out = Float32MultiArray()
        out.data = [l, r]
        self.publisher.publish(out)

def main():
    rclpy.init()
    node = Avoid()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == "__main__":
    main()
