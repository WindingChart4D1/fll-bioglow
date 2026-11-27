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
    # print(robot.angle())
    # turn_to(0)
    # straight(-210)
    # turn_to(45)
    # straight(200)
    # turn_to(50)
    turn_to(45)
    run_motor(ra, speed=-540, seconds=1.13)
    straight(532)
    run_motor(ra, speed=400, seconds=0.7)
    straight(-475, speed=500)
    for i in range(2):
        run_motor(rm, speed=540, seconds=0.25)
        run_motor(lm, speed=540, seconds=0.25)

def run2():
    """
    Uprooting the Forest
    """
    set_values("bare")
    run_motor(la, degrees=100, speed=-500)
    straight(130)
    turn_to(37)
    straight(560)
    run_motor(la, speed=500, seconds=1)
    turn_to(0)
    straight(400)
    turn_to(0)
    run_motor(rm, degrees=10, speed=400, wait_done=True)
    straight(150)
    straight(-50)
    straight(70)
    run_motor(la, degrees=310, speed=-540, wait_done=True)
    wait(1000)
    straight(-200)
    turn_to(30)
    straight(-750, accel=(1000, 1000))

def run3():
    """
    Drone Launch
    """
    set_values("bare")
    straight(530, accel=(150,400))
    run_motor(rm, degrees=130, speed=200, wait_done=True)
    straight(50)
    straight(-72)
    run_motor(rm, degrees=245, speed=540, wait_done=True)
    straight(-40) 
    #dropping attachment
    turn_to(12, absolute=False) #12p
    run_motor(ra, degrees=170, speed=500, wait_done=True)
    wait(500)
    """End of drone mission"""
    turn_to(-80)
    straight(310)
    turn_to(0)
    straight(120)
    run_motor(la, speed=1000, seconds=0.84)
    wait(500)
    """end of monster dropping mission"""
    straight(185)
    turn_to(24)
    straight(100)
    run_motor(la, speed=-200, seconds=1.10)
    wait(750)
    """end of collecting seed"""
    straight(650)

# def run4():
#     """
#     Ant Evicting
#     missions 6, 7, 11
#     seems to be mostly consistent, very occasionally misses the seed 
#     """
#     set_values("bare")
#     straight(490)
#     turn_to(-15)
#     straight(35)
#     run_motor(ra, seconds=0.85, speed=-300, wait_done=True)
#     turn_to(-55)
#     run_motor(ra, seconds=0.55, speed=-350, wait_done=False)
#     straight(219)
#     turn_to(0) #-2.5
#     straight(140, speed=200) #50
#     # straight(-12, speed=250)
#     robot.settings(turn_rate=75, turn_acceleration=150)
#     turn_to(19)
#     straight(15)
#     straight(-60)
#     straight(100)
#     straight(-80)
#     turn_to(-25)
#     straight(-750)

def run4():
    """
    The Shovel
    """
    set_values("bare")
    straight(340)
    run_motor(la, seconds=0.5, speed=-540, wait_done=True)
    straight(-40)
    run_motor(ra, seconds=0.5, speed=540, wait_done=False)
    wait(500)
    straight(40)
    straight(-75)
    # turn_to(-10)
    # wait(1000)
    run_motor(ra, seconds=0.2, speed=-150, wait_done=True)
    turn_to(-5)
    # run_motor(lm, seconds=1.5, speed=-450); run_motor(rm, seconds=1.5, speed=-350)
    # wait(1750)
    # turn_to(-10)
    straight(-117)
    run_motor(ra, seconds=0.5, speed=-200)
    turn_to(-7) # get rid of this ?
    run_motor(la, seconds=0.75, speed=-200)
    straight(-300)

def run5():
    """
    Ant Evicting (from the back)
    missions 6, 7, 11, 12, 15
    """
    set_values("bare")
    straight(710)
    run_motor(la, speed=540, seconds=1.2, wait_done=True)
    straight(5)
    turn_to(42)
    straight(175, accel=(250, 500))
    run_motor(la, speed=-540, seconds=1.7, wait_done=True)
    # la.dc(-100)
    # wait(1500)
    # la.dc(0)
    wait(250)
    # run_motor(lm, speed=540, seconds=0.5, wait_done=True)
    run_motor(la, speed=540, seconds=1.75)
    wait(200)
    straight(-115, speed=300)
    wait(250)
    turn_to(75.5) # used to be 77
    straight(150)
    wait(100)
    straight(-500, accel=(500, 500))
    turn_to(34)
    straight(110)
    straight(190, speed=75, accel=(750, 500)) #speed used to be 75
    straight(-100)
    # turn_to(34)
    # straight(-40)
    turn_to(-40)
    straight(-900)


# def run6():
#     """
#     mission 13 + pick up seed
#     """
#     set_values("bare")
#     straight(35)
#     turn_to(36)
#     straight(750, accel=(2000, 2000)) #400
#     straight(-20, accel=(2000, 2000))
#     straight(-300)
#     # # turn_to(13, absolute=False)
#     run_motor(ra, seconds=1, wait_done=True)
#     # # turn_to(30)
#     # straight(275)
#     # run_motor(la, speed=540, seconds=1, wait_done=True)
#     turn_to(-15, absolute=False)
#     straight(-600)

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
    run_motor(ra, speed=-540, seconds=2.5, wait_done=True)
    # ra.run_until_stalled(-540)
    straight(-45)
    straight(45)
    run_motor(la, speed=540, seconds=1)
    wait(250)
    for i in range(2):
        straight(-50)
        straight(55)
    straight(-400)

def run7():
    """
    Wheel Washing
    """
    set_values("bare")
    for i in range(3):
        straight(600)
        for i in range(2):
            straight(-50)
            straight(50)
            straight(-600)


RUNS = {
    1: run1,
    2: run2,
    3: run3,
    4: run4,
    5: run5,
    6: run6,
    7: run7
}

start_menu(RUNS)n 