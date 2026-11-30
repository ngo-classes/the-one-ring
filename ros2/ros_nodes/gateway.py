"""gateway: one TCP connection to Webots, local ROS topics.
Webots -> sensor_msgs/Float32MultiArray on /proximity
std_msgs/Float32MultiArray on /wheel_speeds -> Webots
"""
import json
import os
import socket
import time
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray

HOST = os.getenv("WEBOTS_BRIDGE_HOST", "host.docker.internal")
PORT = int(os.getenv("WEBOTS_BRIDGE_PORT", "8765"))

class Gateway(Node):
    def __init__(self):
        super().__init__("webots_gateway")
        self.publisher = self.create_publisher(Float32MultiArray, "/proximity", 10)
        self.subscription = self.create_subscription(
            Float32MultiArray, "/wheel_speeds", self.on_wheels, 10
        )
        self.sock = None
        self.buf = b""
        self.next_connect = 0.0
        self.latest_wheels = (0.0, 0.0)
        self.last_wheels = 0.0
        self.create_timer(0.02, self.poll)

    def on_wheels(self, msg):
        if len(msg.data) >= 2:
            self.latest_wheels = (float(msg.data[0]), float(msg.data[1]))
            self.last_wheels = time.monotonic()

    def connect(self):
        if time.monotonic() < self.next_connect:
            return
        try:
            self.sock = socket.create_connection((HOST, PORT), timeout=0.3)
            self.sock.setblocking(False)
            self.buf = b""
            self.get_logger().info(f"Connected to native Webots at {HOST}:{PORT}")
        except OSError:
            self.sock = None
            self.next_connect = time.monotonic() + 2.0

    def drop(self):
        if self.sock is not None:
            self.sock.close()
        self.sock = None
        self.next_connect = time.monotonic() + 1.0
        self.get_logger().warning("Webots disconnected; retrying")

    def poll(self):
        if self.sock is None:
            self.connect()
            return
        try:
            # Send a safe zero command if no control node is active.
            speeds = self.latest_wheels if time.monotonic() - self.last_wheels < 0.5 else (0.0, 0.0)
            packet = (json.dumps({"type": "motors", "left": speeds[0], "right": speeds[1]}) + "\n").encode()
            self.sock.sendall(packet)
            while True:
                try:
                    chunk = self.sock.recv(8192)
                    if not chunk:
                        raise ConnectionError("EOF")
                    self.buf += chunk
                    if len(self.buf) > 65536:
                        raise ValueError("sensor buffer overflow")
                except BlockingIOError:
                    break
            while b"\n" in self.buf:
                line, self.buf = self.buf.split(b"\n", 1)
                message = json.loads(line)
                if message.get("type") == "sensors" and len(message.get("values", [])) == 8:
                    ros_msg = Float32MultiArray()
                    ros_msg.data = [float(x) for x in message["values"]]
                    self.publisher.publish(ros_msg)
        except (OSError, ConnectionError, ValueError, json.JSONDecodeError) as exc:
            self.get_logger().debug(f"TCP connection issue: {exc}")
            self.drop()


def main():
    rclpy.init()
    node = Gateway()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if node.sock:
            node.sock.close()
        node.destroy_node()
        rclpy.shutdown()

if __name__ == "__main__":
    main()
