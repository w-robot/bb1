from pybricks.hubs import PrimeHub
from pybricks.parameters import Button, Color, Direction, Port
from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase


class Robot:
    def __init__(self):
        self.hub = PrimeHub()
        # TODO: swap for the real drivetrain motor ports
        self.left_motor = Motor(Port.A)
        self.right_motor = Motor(Port.B, Direction.COUNTERCLOCKWISE)
        # TODO: measure and set the real wheel diameter and axle track (mm)
        self.drive_base = DriveBase(
            self.left_motor, self.right_motor, wheel_diameter=56, axle_track=114
        )

    def wait_for_start(self):
        while Button.CENTER not in self.hub.buttons.pressed():
            pass
        self.hub.light.on(Color.GREEN)

    def run(self):
        # TODO: mission code goes here
        pass


if __name__ == "__main__":
    robot = Robot()
    robot.wait_for_start()
    robot.run()
