from robot_setup import *

"""
straight(distance(mm), speed(max 540), accel(max 1000, 1000))
turn_to(degrees, absolute=True)
run_motor(motor, degrees, speed(in degrees), wait_done=False)
"""

def run1():
    set_values("bare")
    turn_to(90)

def run2():
    set_values("bare")
    straight(400)
    straight(-125, speed=540, accel=(500, 500))
    turn_to(0)
    straight(-210)
    turn_to(45)
    straight(200)
    turn_to(50)


RUNS = {
    1: run1,
    2: run2,
}

start_menu(RUNS)