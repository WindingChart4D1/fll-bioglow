from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Direction, Port, Button, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# defining robot values
hub = PrimeHub()
hub.display.orientation(up=Side.LEFT)
hub.imu.settings(heading_correction=361)

lm = Motor(Port.E, Direction.COUNTERCLOCKWISE) # left drive motor
rm = Motor(Port.A) # right drive motor
la = Motor(Port.F) # left attachment motor
ra = Motor(Port.B) # right attachment motor
robot = DriveBase(lm, rm, wheel_diameter=62.4, axle_track=137.5)
robot.use_gyro(True)

# settings for each setting of robot
VALUES = {
    "bare": {"speed": 540, "accel": (1000, 500), "turn_rate": 90, "turn_accel": 300},
}

def set_values(setting):
    v = VALUES[setting]
    robot.settings(straight_speed=v["speed"], straight_acceleration=v["accel"], turn_rate=v["turn_rate"], turn_acceleration=v["turn_accel"])

# wrapper functions
def straight(distance, speed=None, accel=None, then=Stop.HOLD):
    old = robot.settings()

    if speed is None:
        speed = old[0]
    if accel is None:
        accel = old[1]

    robot.settings(straight_speed=speed, straight_acceleration=accel)
    robot.straight(distance, then=then)

    robot.settings(straight_speed=old[0], straight_acceleration=old[1])

def turn_to(heading, absolute=True, wait_done=True):
    robot.turn(heading, absolute=absolute, wait=wait_done)

def run_motor(motor, degrees=None, speed=500, seconds=None, wait_done=False):
    if seconds is not None:
        motor.run_time(speed, seconds * 1000, wait=wait_done)
    elif degrees is not None:
        motor.run_angle(speed, degrees, wait=wait_done)
    else:
        raise ValueError("run_motor() needs degrees or seconds")

# menu code

# what leds to turn on in each row for each digit
DIGITS = {
    0: ["111", "101", "101", "101", "111"],
    1: ["010", "110", "010", "010", "111"],
    2: ["111", "001", "111", "100", "111"],
    3: ["111", "001", "111", "001", "111"],
    4: ["101", "101", "111", "001", "001"],
    5: ["111", "100", "111", "001", "111"],
    # 6: ["111", "100", "111", "101", "111"],
    7: ["111", "001", "001", "001", "001"],
    8: ["111", "101", "111", "101", "111"],
    9: ["111", "101", "111", "001", "111"],
}

LETTERS = {
    6: ["10001", "01010", "00100", "01010", "10001"]
}

def show(n):
    if n in LETTERS:
        grid = []
        for row_pattern in LETTERS[n]:
            row = []
            for c in row_pattern:
                if c == "1":
                    row.append(100)
                else:
                    row.append(0)
            grid.append(row)
        hub.display.icon(grid)
        return
    if n < 10:
        hub.display.char(str(n))
        return
    ones = DIGITS[n % 10]
    grid = []
    for r in range(5):
        row = [100, 0]
        for c in ones[r]:
            row.append(100 if c == "1" else 0)
        grid.append(row)
    hub.display.icon(grid)

def menu(options, index):
    hub.system.set_stop_button(None)
    while True:
        show(options[index])
        pressed = hub.buttons.pressed()
        while not pressed:
            wait(10)
            pressed = hub.buttons.pressed()
        while hub.buttons.pressed():
            wait(10)

        if Button.LEFT in pressed:
            index = (index - 1) % len(options)
        elif Button.RIGHT in pressed:
            index = (index + 1) % len(options)
        elif Button.CENTER in pressed:
            hub.system.set_stop_button(Button.CENTER)
            return index

# main menu loop
def start_menu(runs):
    while not hub.imu.ready():
        wait(10)

    options = sorted(runs.keys())
    index = 0

    while True:
        index = menu(options, index)
        selected = options[index]

        robot.reset()
        try:
            runs[selected]()
        except Exception as e:
            print("program", selected, "error:", e)

        timer = StopWatch()
        while not (la.done() and ra.done() and robot.done()) and timer.time() < 5000:
            wait(10)
        robot.stop(); la.stop(); ra.stop()

# robot.straight(500) #forward distance in mm

# print("waiting now")
# wait(3000)
# print("Distance:", robot.distance(), "mm")
# print("Heading error:", robot.angle(), "degrees")

# wait(100)

# robot.turn(90) # turn 90 degrees
# # timer = StopWatch()
# # while not robot.done() and timer.time() < 3000:
# #     wait(10)

# # for i in range(10):
# #     print("Angle:", robot.angle())
# #     print("L Load:", lm.load())
# #     print("R Load:", rm.load())
# #     wait(200)
# for i in range(4):
#     robot.turn(360)

# turn(90)

# print("waiting now")
# wait(500)
# print("Turn result:", robot.angle(), "deg")
# print("Done:", robot.done())
# print("Time:", timer.time(), "ms")
# print("Stalled:", robot.stalled())

# turn(-45)

# print("waiting now")
# wait(500)
# print("Turn result:", robot.angle(), "deg")
