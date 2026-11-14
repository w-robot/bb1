from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Button, Color, Direction, Port
from pybricks.robotics import DriveBase
from pybricks.tools import wait

# ---------- Robot setup ----------

hub = PrimeHub()
hub.system.set_stop_button((Button.LEFT, Button.RIGHT))

left = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right = Motor(Port.B)

left_attachment = Motor(Port.E)
right_attachment = Motor(Port.F)

robot = DriveBase(
    left,
    right,
    wheel_diameter=100.6,
    axle_track=190.7,
)

robot.settings(
    straight_speed=200,
    straight_acceleration=500,
    turn_rate=150,
    turn_acceleration=400,
)

# ---------- Mission runs ----------

def run_leafcutter():
    robot.turn(-25)
    robot.straight(135)
    robot.turn(45)
    robot.straight(320)
    robot.turn(45)
    robot.straight(60)
    robot.turn(-45)
    robot.straight(45)
    robot.turn(-90)

    robot.settings(
        straight_speed=80,
        straight_acceleration=600,
        turn_rate=150,
        turn_acceleration=400,
    )

    robot.straight(180)

    robot.settings(
        straight_speed=200,
        straight_acceleration=500,
        turn_rate=150,
        turn_acceleration=400,
    )

    robot.straight(-110)
    robot.turn(-99)
    robot.straight(500)
    robot.turn(-45)
    robot.straight(200)

def run_righttoleft():
    robot.straight(40)
    robot.turn(45)
    robot.straight(350)
    robot.turn(-45)
    robot.straight(100)
    robot.turn(45)
    robot.straight(200)
    robot.turn(45)
    robot.straight(100)
    robot.turn(-45)
    robot.straight(400)
    robot.turn(45)
    robot.straight(200)

def run_drone():
    robot.straight(500)
    robot.straight(-500)

# Add other run functions above this list.
runs = [
    ("leafcutter", run_leafcutter),
    ("rightoleft", run_righttoleft),
    ("drone", run_drone)
]

# ---------- Run selector ----------

selected = 0

hub.display.number(selected + 1)
print("Ready:", selected + 1, runs[selected][0])

# Release the button used to start the program.
while hub.buttons.pressed():
    wait(5)

while True:
    buttons = hub.buttons.pressed()

    if Button.RIGHT in buttons or Button.LEFT in buttons:
        step = 1 if Button.RIGHT in buttons else -1
        selected = (selected + step) % len(runs)

        hub.display.number(selected + 1)
        print("Selected:", selected + 1, runs[selected][0])

        while hub.buttons.pressed():
            wait(10)

        wait(200)

    elif Button.CENTER in buttons:
        # Release center before the robot starts.
        while hub.buttons.pressed():
            wait(10)

        wait(300)

        name, run = runs[selected]

        # Restore standard settings before each run.
        robot.settings(
            straight_speed=200,
            straight_acceleration=500,
            turn_rate=150,
            turn_acceleration=400,
        )

        print("Starting:", selected + 1, name)
        hub.light.on(Color.GREEN)

        run()

        print("Finished:", selected + 1, name)
        hub.display.char("+")
        wait(500)

        hub.light.off()
        hub.display.number(selected + 1)

        while hub.buttons.pressed():
            wait(10)

    wait(10)
