##
## Author: Kristina Striegnitz
##
## Version: Fall 2011 
##

import pygame
import random
import numpy as np

from vector import Vector
from flocking_character import BeakBall
from moving_ball_2d import MovingBall
from world import World
from watson_ficici_algorithm import *

import matplotlib
from helper_methods import *
from matplotlib import pyplot as plt
import cv2 as cv
from skimage import io,color
from PIL import Image
import os

def get_image():
    #mona = make_random_image(20)
    script_dir = os.path.dirname(__file__)
    file_path = os.path.join(script_dir, "mona-lisa-bw-square.jpeg")
    mona = io.imread(file_path)
    mona = color.rgb2gray(mona)
    mona = cv.resize(mona, (20, 20))
    return mona

def get_image_40():
    #mona = make_random_image(20)
    script_dir = os.path.dirname(__file__)
    file_path = os.path.join(script_dir, "mona-lisa-bw-square.jpeg")
    mona = io.imread(file_path)
    mona = color.rgb2gray(mona)
    mona = cv.resize(mona, (40, 40))
    return mona

def convert_target_genes(tgenes):
  ''' Convert an 2d array of float values between 0 and 1
  to an array of values between 0 and 255.
  '''
  return (tgenes * 255).astype(np.uint8)

def run_game(image: np.ndarray, time_limit, popsize):

    
    ## Initialize the pygame submodules and set up the display window.
    pygame.init()

    width = 1024
    height = 768
    my_win = pygame.display.set_mode((width,height))

    ## setting up the game world
    world = World (width, height)

    ## our character
    swarm = []
    for i in range(0,popsize):
        x = random.randint(0,width)
        y = random.randint(0,height)
        xv = random.choice([-200, 200])
        yv = random.choice([-200, 200])
        c = BeakBall (x, y, 10, 1, pygame.color.Color("darkorange"), xv, yv, random.uniform(200.0,400.0), random.randint(200,400), image)
        swarm += [c]

    ## the target
    target = MovingBall (150, 175, 20, float('inf'), pygame.color.Color("gray14"), 100, 100)
    
    ## setting up the clock
    clock = pygame.time.Clock()
    dt = 0

    ## Setting up experiment variables
    keepGoing = True
    time  = 0  
    bestfits = [] #initialize a list of best fits
    bestfitspop = []
    avg_fitness = []
    
    ## The game loop starts here.


    while (keepGoing):

        dt = clock.tick()
        if dt > 500:
            continue

        ## Handle events.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                keepGoing = False

        mousepos = pygame.mouse.get_pos()
        mousepos = Vector(mousepos[0],mousepos[1])
        #target.p = mousepos
        
        ## Simulate game world
        target.move (dt, world)
        target.collide_edge (world)


        center = Vector(0,0)
        most_fit_c = swarm[0]
        fitsum = 0

        for c in swarm:
            center = center.plus(c.p)
            c.steering = []
            c.arrive (target, 1.0/10)
            c.cohesion(swarm, 10.0/100)
            c.separation(swarm, 1.0)
            c.align(swarm, 1.0/20)

            c.apply_steering()
            c.move(dt, world)
            c.collide_edge (world)
            c.reassess_fitness()
            if c.fitness > most_fit_c.fitness:
                most_fit_c = c
            fitsum+= c.fitness
        bestfits.append(most_fit_c.fitness)
        bestfitspop.append(most_fit_c.image_array)
        avg_fitness.append(fitsum/popsize)


        center = center.times(1.0/len(swarm))
        
        ## Rendering
        # Draw frame
        my_win.fill(pygame.color.Color("gray14"))


        pygame.draw.circle(my_win,pygame.color.Color("gray14"),(int(center.x),int(center.y)),10)
        target.draw(my_win)
        for c in swarm:
            c.draw(my_win)

        # Swap display
        pygame.display.update()

        time+=1
        if time >= time_limit:
            keepGoing = False

    ## The game loop ends here.
    children = []
    for c in swarm:
        children.append(c.children)


    pygame.quit()
    return bestfits, bestfitspop, children, avg_fitness

def run_game_fast(image: np.ndarray, time_limit, popsize):

    
    ## Initialize the pygame submodules and set up the display window.
    pygame.init()

    width = 1024
    height = 768
    my_win = pygame.display.set_mode((width,height))

    ## setting up the game world
    world = World (width, height)

    ## our character
    swarm = []
    for i in range(0,popsize):
        x = random.randint(0,width)
        y = random.randint(0,height)
        xv = random.choice([-200, 200])
        yv = random.choice([-200, 200])
        c = BeakBall (x, y, 10, 1, pygame.color.Color("darkorange"), xv, yv, random.uniform(100.0,1000.0), random.randint(500,1000), image)
        swarm += [c]

    ## the target
    target = MovingBall (150, 175, 20, float('inf'), pygame.color.Color("gray14"), 100, 100)
    
    ## setting up the clock
    clock = pygame.time.Clock()
    dt = 0

    ## Setting up experiment variables
    keepGoing = True
    time  = 0  
    bestfits = [] #initialize a list of best fits
    bestfitspop = []
    avg_fitness = []
    
    ## The game loop starts here.


    while (keepGoing):

        dt = clock.tick()
        if dt > 500:
            continue

        ## Handle events.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                keepGoing = False

        mousepos = pygame.mouse.get_pos()
        mousepos = Vector(mousepos[0],mousepos[1])
        #target.p = mousepos
        
        ## Simulate game world
        target.move (dt, world)
        target.collide_edge (world)


        center = Vector(0,0)
        most_fit_c = swarm[0]
        fitsum = 0

        for c in swarm:
            center = center.plus(c.p)
            c.steering = []
            c.arrive (target, 1.0/10)
            c.cohesion(swarm, 10.0/100)
            c.separation(swarm, 1.0)
            c.align(swarm, 1.0/20)

            c.apply_steering()
            c.move(dt, world)
            c.collide_edge (world)
            c.reassess_fitness()
            if c.fitness > most_fit_c.fitness:
                most_fit_c = c
            fitsum+= c.fitness
        bestfits.append(most_fit_c.fitness)
        bestfitspop.append(most_fit_c.image_array)
        avg_fitness.append(fitsum/popsize)


        center = center.times(1.0/len(swarm))
        
        ## Rendering
        # Draw frame
        my_win.fill(pygame.color.Color("gray14"))


        pygame.draw.circle(my_win,pygame.color.Color("gray14"),(int(center.x),int(center.y)),10)
        target.draw(my_win)
        for c in swarm:
            c.draw(my_win)

        # Swap display
        pygame.display.update()

        time+=1
        if time >= time_limit:
            keepGoing = False

    ## The game loop ends here.
    children = []
    for c in swarm:
        children.append(c.children)


    pygame.quit()
    return bestfits, bestfitspop, children, avg_fitness


def run_game_enrg(image: np.ndarray, time_limit, popsize):

    
    ## Initialize the pygame submodules and set up the display window.
    pygame.init()

    width = 1024
    height = 768
    my_win = pygame.display.set_mode((width,height))

    ## setting up the game world
    world = World (width, height)

    ## our character
    swarm = []
    for i in range(0,popsize):
        x = random.randint(0,width)
        y = random.randint(0,height)
        xv = random.choice([-200, 200])
        yv = random.choice([-200, 200])
        c = BeakBall (x, y, 10, 1, pygame.color.Color("darkorange"), xv, yv, random.uniform(100.0,1000.0), random.randint(500,1000), image)
        swarm += [c]

    ## the target
    target = MovingBall (150, 175, 20, float('inf'), pygame.color.Color("gray14"), 100, 100)
    
    ## setting up the clock
    clock = pygame.time.Clock()
    dt = 0

    ## Setting up experiment variables
    keepGoing = True
    time  = 0  
    bestfits = [] #initialize a list of best fits
    bestfitspop = []
    avg_fitness = []
    
    ## The game loop starts here.


    while (keepGoing):

        dt = clock.tick()
        if dt > 500:
            continue

        ## Handle events.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                keepGoing = False

        mousepos = pygame.mouse.get_pos()
        mousepos = Vector(mousepos[0],mousepos[1])
        #target.p = mousepos
        
        ## Simulate game world
        target.move (dt, world)
        target.collide_edge (world)


        center = Vector(0,0)
        most_fit_c = swarm[0]
        fitsum = 0

        for c in swarm:
            center = center.plus(c.p)
            c.steering = []
            c.arrive (target, 1.0/10)
            c.cohesion(swarm, 10.0/100)
            c.separation_adjusted_for_energy(swarm, 1.0)
            c.align(swarm, 1.0/20)

            c.apply_steering()
            c.move(dt, world)
            c.collide_edge (world)
            c.reassess_fitness()
            if c.fitness > most_fit_c.fitness:
                most_fit_c = c
            fitsum+= c.fitness
        bestfits.append(most_fit_c.fitness)
        bestfitspop.append(most_fit_c.image_array)
        avg_fitness.append(fitsum/popsize)


        center = center.times(1.0/len(swarm))
        
        ## Rendering
        # Draw frame
        my_win.fill(pygame.color.Color("gray14"))


        pygame.draw.circle(my_win,pygame.color.Color("gray14"),(int(center.x),int(center.y)),10)
        target.draw(my_win)
        for c in swarm:
            c.draw(my_win)

        # Swap display
        pygame.display.update()

        time+=1
        if time >= time_limit:
            keepGoing = False

    ## The game loop ends here.
    children = []
    for c in swarm:
        children.append(c.children)


    pygame.quit()
    return bestfits, bestfitspop, children, avg_fitness


