#!/usr/bin/env pybricks-micropython

"""
MISSION ROBOT

TASKS:
1. Lift forklift UP at start
2. Follow line
3. Turn right
4. Follow line
5. Turn left to first task
6. Lower forklift
7. Reverse
8. Turn left
9. Follow line
10. Lift forklift UP
11. Turn left
12. Return home
"""

# =============================================================================
# IMPORTS
# =============================================================================

from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor, ColorSensor
from pybricks.parameters import Port
from pybricks.robotics import DriveBase
from pybricks.tools import wait

# =============================================================================
# SETUP
# =============================================================================

ev3 = EV3Brick()

# Drive motors
left_motor = Motor(Port.B)
right_motor = Motor(Port.C)

# Forklift motor
lift_motor = Motor(Port.A)

# Color sensor
line_sensor = ColorSensor(Port.S3)

# Robot setup
robot = DriveBase(left_motor, right_motor, 56, 121)

# =============================================================================
# CALIBRATION
# =============================================================================

# ----- BLACK -----

ev3.screen.clear()
ev3.screen.draw_text(0, 20, "Place on BLACK")
ev3.screen.draw_text(0, 50, "Press any btn")

while len(ev3.buttons.pressed()) == 0:
    wait(10)

black_value = line_sensor.reflection()

ev3.speaker.beep()

while len(ev3.buttons.pressed()) > 0:
    wait(10)

# ----- WHITE -----

ev3.screen.clear()
ev3.screen.draw_text(0, 20, "Place on WHITE")
ev3.screen.draw_text(0, 50, "Press any btn")

while len(ev3.buttons.pressed()) == 0:
    wait(10)

white_value = line_sensor.reflection()

ev3.speaker.beep()

while len(ev3.buttons.pressed()) > 0:
    wait(10)

# ----- THRESHOLD -----

TARGET_THRESHOLD = (black_value + white_value) / 2

# =============================================================================
# SETTINGS
# =============================================================================

DRIVE_SPEED = 140
PROPORTIONAL_GAIN = 1.2

# =============================================================================
# LINE FOLLOW FUNCTION
# =============================================================================

def follow_line(distance):

    robot.reset()

    while True:

        # Read sensor
        reflection = line_sensor.reflection()

        # Calculate error
        error = reflection - TARGET_THRESHOLD

        # Steering correction
        steering = error * PROPORTIONAL_GAIN

        # Drive robot
        robot.drive(DRIVE_SPEED, steering)

        # Stop after distance
        if robot.distance() >= distance:
            break

        wait(10)

    robot.stop()

# =============================================================================
# START MISSION
# =============================================================================

ev3.screen.clear()
ev3.screen.draw_text(0, 40, "MISSION START")

ev3.speaker.beep()

# =============================================================================
# STEP 1
# Lift forklift UP before moving
# =============================================================================

lift_motor.run_angle(100, -280)

wait(500)

# =============================================================================
# STEP 2
# Follow line from start
# =============================================================================

follow_line(510)

# =============================================================================
# STEP 3
# Turn RIGHT
# =============================================================================

robot.turn(80)

# =============================================================================
# STEP 4
# Continue following line
# =============================================================================

follow_line(600)

# =============================================================================
# STEP 5
# Turn LEFT toward first task
# =============================================================================

robot.turn(80)
robot.straight(110)
robot.turn(165)

# =============================================================================
# STEP 6
# Move closer to task
# =============================================================================

robot.straight(90)

# =============================================================================
# STEP 7
# LOWER forklift
# =============================================================================

lift_motor.run_angle(100, 180)

wait(500)

# =============================================================================
# STEP 8
# Reverse backwards
# =============================================================================

robot.straight(-50)
lift_motor.run_angle(100, -280)
robot.straight(75)

# =============================================================================
# STEP 9
# Turn LEFT
# =============================================================================

robot.turn(-75)
lift_motor.run_angle(100, 280)

# =============================================================================
# STEP 10
# Follow line to second task
# =============================================================================

follow_line(530)

# =============================================================================
# STEP 11
# Raise forklift UP
# =============================================================================

lift_motor.run_angle(200, -180)

wait(500)

# =============================================================================
# STEP 12
# Turn LEFT
# =============================================================================

robot.straight(-30)
robot.turn(-45)
lift_motor.run_angle(200, 180)

# =============================================================================
# STEP 13
# Return HOME following line
# =============================================================================

follow_line(400)

# =============================================================================
# FINISH
# =============================================================================

robot.stop()

ev3.screen.clear()
ev3.screen.draw_text(0, 40, "MISSION DONE")

ev3.speaker.beep()
wait(500)
ev3.speaker.beep()
wait(500)
ev3.speaker.beep()