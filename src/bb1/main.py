from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Button, Color, Direction, Port
from pybricks.robotics import DriveBase
from pybricks.tools import StopWatch, wait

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
#robot.use_gyro(True)
def reset_robot():
    robot.settings(
        straight_speed=200,
        straight_acceleration=500,
        turn_rate=150,
        turn_acceleration=400,
)

def face_start():
    error = ((robot.angle() + 180) % 360) - 180   # shortest way round, -180..180
    robot.turn(-error)

def run_angle_timeout(*moves, timeout=None):
    # Like run_angle, but gives up if a motor is stuck so the mission carries on.
    # Pass motor, speed, angle (or two sets of them to run both at once).
    # Default timeout: how long the move should take, plus 1 second.
    groups = [moves[i:i + 3] for i in range(0, len(moves), 3)]
    expected = 0
    for motor, speed, angle in groups:
        motor.run_angle(speed, angle, wait=False)
        expected = max(expected, abs(angle) * 1000 // abs(speed))
    if timeout is None:
        timeout = expected + 1000
    timer = StopWatch()
    while not all(motor.done() for motor, _, _ in groups):
        if timer.time() > timeout:
            for motor, _, _ in groups:
                motor.stop()  # stuck: stop pushing
            return
        wait(10)


# ---------- Mission runs ----------

def run_leafcutter():
    robot.turn(-25)
    robot.straight(240)
    robot.turn(45)
    robot.straight(260)

    robot.turn(-30)
    robot.straight(20)

    robot.turn(-45)
    robot.straight(341)

    robot.turn(135)

    robot.settings(
        straight_speed=80,
        straight_acceleration=600,
        turn_rate=150,
        turn_acceleration=400,
    )

    robot.straight(185)

    robot.settings(
        straight_speed=200,
        straight_acceleration=500,
        turn_rate=150,
        turn_acceleration=400,
    )

    robot.straight(-110)
    robot.turn(95)
    robot.straight(800)

def run_compost():
    robot.straight(220)
    run_angle_timeout(left_attachment, 25, 25)
    run_angle_timeout(right_attachment, 450, -90)
    wait(400)
    run_angle_timeout(left_attachment, 15,-40)
    robot.straight(-150)
    run_angle_timeout(right_attachment, 450, 90)
    robot.straight(-150)
    run_angle_timeout(left_attachment, 300, 15)

def run_humongous_fungus():
    robot.turn(-30)
    robot.straight(110)
    robot.turn(30)
    robot.straight(329)
    robot.turn(-30)
    robot.straight(134)
    robot.turn(30)
    robot.straight(184)
    run_angle_timeout(left_attachment, 100, -30)
    wait(400)
    robot.turn(-65)
    run_angle_timeout(left_attachment, 100, 30)
    robot.straight(-69)
    
    robot.straight(50)
    robot.reset()
    robot.straight(-749)

def run_right_to_left():
    robot.straight(112)
    robot.turn(28)
    robot.straight(19)
    robot.turn(20)
    robot.straight(259)
    robot.turn(-36)
    robot.straight(199)
    robot.turn(-17)
    robot.straight(266)
    robot.turn(-30)
    robot.straight(642)

def run_tangeled():
    robot.straight(375)
    run_angle_timeout(right_attachment, 300, 92)
    wait(500)
    robot.straight(-375)
    run_angle_timeout(right_attachment, 300, -92)

def run_drone():
    robot.straight(500)
    robot.straight(-500)

# Add other run functions above this list.
runs = [
    ("leafcutter", run_leafcutter),
    ("humoungusfungus", run_humongous_fungus),
    ("compost", run_compost),
    ("rightoleft", run_right_to_left),
    ("tangled", run_tangeled),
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

        reset_robot()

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
