from controller import Robot

STEP_MS = 64
MAX_SPEED = 6.28
THRESHOLD = 80.0  # raw e-puck IR sensor units

robot = Robot()
sensors = [robot.getDevice(f"ps{i}") for i in range(8)]
for sensor in sensors:
    sensor.enable(STEP_MS)

left_motor = robot.getDevice("left wheel motor")
right_motor = robot.getDevice("right wheel motor")
for motor in (left_motor, right_motor):
    motor.setPosition(float("inf"))
    motor.setVelocity(0.0)

while robot.step(STEP_MS) != -1:
    values = [sensor.getValue() for sensor in sensors]
    obstacle_right = any(values[i] > THRESHOLD for i in (0, 1, 2))
    obstacle_left = any(values[i] > THRESHOLD for i in (5, 6, 7))

    left_speed, right_speed = 0.5 * MAX_SPEED, 0.5 * MAX_SPEED
    if obstacle_left:
        left_speed, right_speed = 0.5 * MAX_SPEED, -0.5 * MAX_SPEED
    elif obstacle_right:
        left_speed, right_speed = -0.5 * MAX_SPEED, 0.5 * MAX_SPEED

    left_motor.setVelocity(left_speed)
    right_motor.setVelocity(right_speed)
