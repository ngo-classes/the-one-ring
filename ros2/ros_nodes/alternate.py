"""Replacement controller: Slow forward motion with an in-place right turn when the front is obstructed.
Stop the avoid.py process BEFORE starting this process.
"""
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray

class Alternate(Node):
    def __init__(self):
        super().__init__("alternate_controller")
        self.pub = self.create_publisher(Float32MultiArray, "/wheel_speeds", 10)
        self.create_subscription(Float32MultiArray, "/proximity", self.on_sensor, 10)

    def on_sensor(self, msg):
        values = list(msg.data)
        if len(values) < 8:
            return
        # Intentionally simple alternative behavior: always turn right near a wall.
        blocked = max(values[0], values[7]) > 65.0
        wheel_speeds = [2.0, -2.0] if blocked else [2.0, 2.0]
        out = Float32MultiArray()
        out.data = wheel_speeds
        self.pub.publish(out)

def main():
    rclpy.init()
    node = Alternate()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == "__main__":
    main()
