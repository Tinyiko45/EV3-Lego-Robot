#!/usr/bin/env pybricks-micropython

# =============================================================================
# IMPORTS
# =============================================================================

from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor, ColorSensor, UltrasonicSensor
from pybricks.parameters import Port, Color
from pybricks.robotics import DriveBase
from pybricks.tools import wait

# =============================================================================
# SETUP
# =============================================================================

ev3 = EV3Brick()

# Motors
left_motor = Motor(Port.B)
right_motor = Motor(Port.C)
lift_motor = Motor(Port.A)

# Sensors
line_sensor = ColorSensor(Port.S3)
distance_sensor = UltrasonicSensor(Port.S4)

# Drive base
robot = DriveBase(
    left_motor,
    right_motor,
    wheel_diameter=56,
    axle_track=121
)

# =============================================================================
# SETTINGS
# =============================================================================

# Obstacle detection distance
OBSTACLE_DISTANCE = 80  # mm

# Line-following settings
DRIVE_SPEED = 80
PROPORTIONAL_GAIN = 1.8

# Forklift settings
LIFT_SPEED = 150
LIFT_TIME = 2000

# =============================================================================
# OBSTACLE DETECTION
# =============================================================================

def check_obstacle():

    if distance_sensor.distance() < OBSTACLE_DISTANCE:

        robot.stop()

        ev3.screen.clear()
        ev3.screen.draw_text(0, 40, "OBSTACLE!")

        # Wait until obstacle removed
        while distance_sensor.distance() < OBSTACLE_DISTANCE:

            try:
                ev3.speaker.play_file("0525.WAV")

            except:
                ev3.speaker.beep()

            wait(300)

        ev3.speaker.beep(1000, 300)

# =============================================================================
# CALIBRATION
# =============================================================================

def calibrate(label):

    ev3.screen.clear()
    ev3.screen.draw_text(0, 20, "Place on")
    ev3.screen.draw_text(0, 40, label)
    ev3.screen.draw_text(0, 70, "Press button")

    # Wait for button press
    while len(ev3.buttons.pressed()) == 0:
        wait(10)

    value = line_sensor.reflection()

    ev3.speaker.beep()

    # Wait for button release
    while len(ev3.buttons.pressed()) > 0:
        wait(10)

    return value

# =============================================================================
# CALIBRATE SENSOR
# =============================================================================

black_value = calibrate("BLACK")
white_value = calibrate("WHITE")

TARGET_THRESHOLD = (black_value + white_value) / 2

# Display calibration values
ev3.screen.clear()
ev3.screen.draw_text(0, 20, "Black: " + str(black_value))
ev3.screen.draw_text(0, 40, "White: " + str(white_value))

wait(2000)

# =============================================================================
# LINE FOLLOWING
# =============================================================================

def follow_line_until_red():

    while True:

        # Check obstacle
        check_obstacle()

        # Stop on RED
        if line_sensor.color() == Color.RED:

            robot.stop()
            break

        # Read reflected light
        reflection = line_sensor.reflection()

        # CORRECT steering direction
        error = reflection - TARGET_THRESHOLD

        # Proportional steering
        turn_rate = error * PROPORTIONAL_GAIN

        # Limit steering
        if turn_rate > 60:
            turn_rate = 60

        if turn_rate < -60:
            turn_rate = -60

        # Drive
        robot.drive(DRIVE_SPEED, turn_rate)

        # Stability delay
        wait(20)

# =============================================================================
# FORKLIFT FUNCTIONS
# =============================================================================

def raise_forks():

    ev3.screen.clear()
    ev3.screen.draw_text(0, 40, "LIFTING")

    try:
        ev3.speaker.play_file("backing_alert.wav")
    except:
        ev3.speaker.beep()

    # Lift up
    lift_motor.run_time(
        -LIFT_SPEED,
        LIFT_TIME
    )

def lower_forks():

    ev3.screen.clear()
    ev3.screen.draw_text(0, 40, "LOWERING")

    try:
        ev3.speaker.play_file("backing_alert.wav")
    except:
        ev3.speaker.beep()

    # Lift down
    lift_motor.run_time(
        LIFT_SPEED,
        LIFT_TIME
    )

# =============================================================================
# START
# =============================================================================

ev3.screen.clear()
ev3.screen.draw_text(0, 40, "STARTING")

ev3.speaker.beep()

wait(1000)

# =============================================================================
# DRIVE TO DESTINATION
# =============================================================================

follow_line_until_red()

# =============================================================================
# DESTINATION
# =============================================================================

robot.stop()

ev3.screen.clear()
ev3.screen.draw_text(0, 40, "DESTINATION")

ev3.speaker.beep()

wait(1000)

# =============================================================================
# PICK UP LOAD
# =============================================================================

raise_forks()

wait(1000)

# =============================================================================
# ROBOT SETTINGS
# =============================================================================

robot.settings(
    straight_speed=120,
    straight_acceleration=200,
    turn_rate=80,
    turn_acceleration=150
)

# =============================================================================
# TURN AROUND
# =============================================================================

robot.turn(170)

wait(500)

# =============================================================================
# RETURN HOME
# =============================================================================

follow_line_until_red()

# =============================================================================
# ARRIVED HOME
# =============================================================================

robot.stop()

ev3.screen.clear()
ev3.screen.draw_text(0, 40, "HOME")

ev3.speaker.beep()

wait(1000)

# =============================================================================
# DROP LOAD
# =============================================================================

lower_forks()

roboto.straight(-200)
robot.turn(360)

wait(1000)

# =============================================================================
# FINISH
# =============================================================================

robot.stop()

ev3.screen.clear()
ev3.screen.draw_text(0, 40, "MISSION DONE")

try:
    ev3.speaker.play_file("celebrate.WAV") 
except:
    ev3.speaker.beep()

wait(200)