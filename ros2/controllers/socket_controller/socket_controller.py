"""
All ROS processes live in Docker. TCP only connects a native Webots process
on the host to one ROS gateway process in the container.
"""
import json
import select
import socket
import time
from controller import Robot

STEP_MS = 64
PORT = 8765
MAX_SPEED = 6.28
TIMEOUT = 0.8  # stop wheels if commands cease arriving (wall clock)

robot = Robot()
sensors = [robot.getDevice(f"ps{i}") for i in range(8)]
for sensor in sensors:
    sensor.enable(STEP_MS)

left_motor = robot.getDevice("left wheel motor")
right_motor = robot.getDevice("right wheel motor")
for motor in (left_motor, right_motor):
    motor.setPosition(float("inf"))
    motor.setVelocity(0.0)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("0.0.0.0", PORT))
server.listen(1)
server.setblocking(False)
print(f"[Webots bridge] Listening on TCP {PORT}; waiting for the ROS gateway", flush=True)

client = None
buffer = b""
last_command = 0.0

def disconnect():
    global client, buffer, last_command
    if client is not None:
        try:
            client.close()
        except OSError:
            pass
    client = None
    buffer = b""
    last_command = 0.0
    left_motor.setVelocity(0.0)
    right_motor.setVelocity(0.0)

while robot.step(STEP_MS) != -1:
    if client is None:
        try:
            client, address = server.accept()
            client.setblocking(False)
            buffer = b""
            print(f"[Webots bridge] Connected: {address}", flush=True)
        except BlockingIOError:
            pass

    if client is not None:
        try:
            while True:
                readable, _, _ = select.select([client], [], [], 0)
                if not readable:
                    break
                data = client.recv(4096)
                if not data:
                    raise ConnectionError("gateway disconnected")
                buffer += data
                if len(buffer) > 32768:
                    raise ValueError("incoming message too long")
                while b"\n" in buffer:
                    line, buffer = buffer.split(b"\n", 1)
                    message = json.loads(line)
                    if message.get("type") == "motors":
                        left = max(-MAX_SPEED, min(MAX_SPEED, float(message["left"])))
                        right = max(-MAX_SPEED, min(MAX_SPEED, float(message["right"])))
                        left_motor.setVelocity(left)
                        right_motor.setVelocity(right)
                        last_command = time.monotonic()

            if time.monotonic() - last_command > TIMEOUT:
                left_motor.setVelocity(0.0)
                right_motor.setVelocity(0.0)

            payload = {"type": "sensors", "values": [s.getValue() for s in sensors]}
            packet = (json.dumps(payload) + "\n").encode("utf-8")
            # Avoid blocking Webots' simulation loop when the receiving process stalls.
            writable = select.select([], [client], [], 0)[1]
            if writable:
                count = client.send(packet)
                if count != len(packet):
                    raise ConnectionError("partial sensor write")
        except (OSError, ConnectionError, ValueError, KeyError, json.JSONDecodeError) as exc:
            print(f"[Webots bridge] Disconnected: {exc}", flush=True)
            disconnect()
