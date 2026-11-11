from robot_setup import *

"""
straight(distance(mm), speed(max 540), accel(max 1000, 1000))
turn_to(heading, absolute=True, wait_done=True)
run_motor(motor, degrees=None, seconds=None, speed=500, wait_done=False)
"""

def run1():
    """
    The Seed Heist
    missions 2 and 3
    100% accuracy/consistency
    """
    set_values("bare")
    straight(390)
    straight(-350, accel=(500, 500))
    print(robot.angle())
    # turn_to(0)
    # straight(-210)
    # turn_to(45)
    # straight(200)
    # turn_to(50)
    turn_to(45)
    run_motor(ra, speed=-540, seconds=1.125)
    straight(525)
    run_motor(ra, speed=540, seconds=0.7)
    straight(-475)
    for i in range(2):
        run_motor(rm, speed=540, seconds=0.25)
        run_motor(lm, speed=540, seconds=0.25)
    straight(-15)
    run_motor(la, speed=540, seconds=1)

def run2():
    set_values("bare")
    # run_motor(lm, seconds=2.25, speed=540, wait_done=False); run_motor(rm, seconds=2.25, speed=420, wait_done=False)
    # wait(2300)
    # turn_to(35)
    # straight(75)
    # wait(100)
    # run_motor(lm, seconds=1, speed=275, wait_done=False); run_motor(rm, seconds=1, speed=540, wait_done=False)
    # wait(1100)
    straight(100)
    turn_to(37)
    straight(575)
    # turn_to(0)
    # straight(5)
    turn_to(-1)
    straight(200, speed=200)
    # straight(-10)
    straight(500)
    straight(-50)
    straight(150)
    #turn_to(1)
    # for i in range(5):
    #     straight(25, accel=(1000, 1000))
    #     straight(-25, accel=(1000, 1000))
    #straight(-75)
    #straight(100, accel=(1000, 1000))
    # run_motor(rm, seconds=0.75)
    run_motor(la, seconds=1, speed=-540)
    wait(1000)
    run_motor(lm, seconds=1, speed=-350, wait_done=False); run_motor(rm, seconds=1, speed=-540, wait_done=False)
    wait(1250)
    straight(-650)

def run3():
    """
    Placeholder name
    drone
    """
    set_values("bare")
    straight(600, accel=(100, 1000))
    turn_to(-21)
    straight(55)
    turn_to(-25)
    straight(-25)
    turn_to(-28, absolute=False)
    straight(20)
    run_motor(la, seconds=1, speed=540)
    wait(1000)
    turn_to(0)
    straight(-10)
    run_motor(lm, seconds=1, speed=-540, wait_done=False); run_motor(rm, seconds=1, speed=-200, wait_done=False)
    wait(1250)
    run_motor(lm, seconds=1, speed=-540, wait_done=False); run_motor(rm, seconds=1, speed=20, wait_done=False)
    # run_motor(lm, seconds=1, speed=200, wait_done=False); run_motor(rm, seconds=1, speed=540, wait_done=False)
    wait(1250)
    straight(15)
    turn_to(-55)
    straight(150)
    run_motor(lm, seconds=1.5, speed=540, wait_done=False); run_motor(rm, seconds=1.5, speed=300, wait_done=False)
    wait(1600)
    run_motor(lm, seconds=3.2, speed=540, wait_done=False); run_motor(rm, seconds=3.2, speed=510, wait_done=False)
    wait(3350)
def run4():
    """
    Ant Evicting
    missions 6, 7, 11
    seems to be mostly consistent, very occasionally misses the seed 
    """
    set_values("bare")
    straight(490)
    turn_to(-15)
    straight(35)
    run_motor(ra, seconds=0.85, wait_done=True)
    turn_to(-55)
    straight(219)
    turn_to(0) #-2.5
    straight(140, speed=200) #50
    # straight(-12, speed=250)
    turn_to(19)
    straight(-80)
    straight(60)
    straight(-55)
    turn_to(-25)
    straight(-750)


def run5():
    """
    mission 13 + pick up seed
    """
    set_values("bare")
    straight(35)
    turn_to(36)
    straight(750, accel=(2000, 2000)) #400
    straight(-20, accel=(2000, 2000))
    straight(-300)
    # # turn_to(13, absolute=False)
    run_motor(ra, seconds=1, wait_done=True)
    # # turn_to(30)
    # straight(275)
    # run_motor(la, speed=540, seconds=1, wait_done=True)
    turn_to(-15, absolute=False)
    straight(-600)
def run6():
    """
    Eat Nuts!
    mission 14
    100% accuracy/consistency
    """
    set_values("bare")
    straight(310)
    run_motor(la, speed=-540, seconds=0.85, wait_done=True)
    straight(30)
    run_motor(ra, speed=-350, seconds=3.25, wait_done=True)
    straight(-45)
    straight(45)
    run_motor(la, speed=540, seconds=1)
    wait(250)
    straight(-400)



RUNS = {
    1: run1,
    2: run2,
    3: run3,
    4: run4,
    5: run5,
    6: run6
}

start_menu(RUNS)