import numpy as np
import pygame
from moving_ball_2d import MovingBall
from vector import Vector
from helper_methods import *
from watson_ficici_algorithm import *


class BeakBall (MovingBall):

    beak_tip = Vector(0,20)

    steering = []

    def __init__(self, x, y, r, m, color, xv, yv, acc, speed, image):
        super().__init__(x, y, r, m, color, xv, yv)
        
        self.image_array = make_random_image(image.shape)
        
        self.image_surface = pygame.surfarray.make_surface(np.stack([self.image_array]*3, axis=-1))

        self.source_image = image

        self.energy_level = normalize(eval_fun_images(self.source_image, self.image_array), self.image_array.shape[0])

        self.fitness = eval_fun_images(self.source_image, self.image_array)

        self.max_acceleration = acc

        self.speedlimit = Vector(speed,speed)

        self.children = 0


    def draw (self, window):
        rect = self.image_surface.get_rect(center=(int(self.p.x), int(self.p.y)))
        window.blit(self.image_surface, rect)
        #pygame.draw.circle(window, self.color, (int(self.p.x),int(self.p.y)),self.r)
        # speed = self.v.length()
        # if speed != 0:
        #     self.beak_tip = self.v.normalize().times(20)
        # #pygame.draw.line(window,self.color,(int(self.p.x),int(self.p.y)),(self.p.x+self.beak_tip.x,self.p.y+self.beak_tip.y), 3)

        # for vec in self.steering:
        #     arrowvec = Vector(0,0)
        #     arrowvec = arrowvec.plus(vec)
        #     arrowvec = arrowvec.plus(self.p)
        #     #pygame.draw.line(window,pygame.color.Color("red"),(int(self.p.x),int(self.p.y)),(arrowvec.x,arrowvec.y),2)


    def __str__ (self):
        return str(self.p)+", "+str(self.v)+", "+str(self.a) 
    
    def reassess_energy(self):
        self.energy_level = normalize(eval_fun_images(self.source_image, self.image_array), self.image_array.shape[0])

    def reassess_fitness(self):
        self.fitness = eval_fun_images(self.source_image, self.image_array)


    def apply_steering (self):
        for s in self.steering:
            self.v = self.v.plus(s)



    def cohesion (self, others, weight):
        """ The direction of the desired velocity is toward the center
        of all the swarm, i.e. toward the average position of all the
        other swarm members."""

        if len(others) > 1:
            center = Vector(0,0)
            for o in others:
                if o != self:
                    center = center.plus(o.p)
            num_of_others = len(others)-1
            center = center.times(1.0/num_of_others)

            desired_velocity = center.minus(self.p)
            velocity_adjustment = desired_velocity.minus(self.v) 

            self.steering += [velocity_adjustment.times(weight)]

    
    def send_genes (self, other):
        """ Send your genetic material to another flocking character in the minimum radius.
        The likelyhood of genes being sent depends on this character's energy level.
        """
        if probability(self.energy_level):
            other.receive_genes(self, self.image_array)
            #self.energy_level -= 0.05

    def send_genes_adjusted_for_energy (self, other):
        """ Send your genetic material to another flocking character in the minimum radius.
        The likelyhood of genes being sent depends on this character's energy level.
        """
        if probability(self.energy_level):
            other.receive_genes_adjusted_for_energy(self, self.image_array)
            #self.energy_level -= 0.05

    def receive_genes(self, other, genes):
        ''' Receive genetic material from another flocking character.
        '''
        if other.energy_level > self.energy_level:
            diff = other.energy_level - self.energy_level
            self.reassess_fitness()
            self.image_array = exchange_genes(self.image_array, other.image_array, diff)
            self.reassess_fitness()
            self.reassess_energy()
            other.children +=1
            self.image_surface = pygame.surfarray.make_surface(np.stack([self.image_array]*3, axis=-1))

    def receive_genes_adjusted_for_energy(self, other, genes):
        ''' Receive genetic material from another flocking character.
        '''
        diff = other.energy_level - self.energy_level
        if other.energy_level > self.energy_level:
            self.reassess_fitness()
            prev_fitness = self.fitness
            self.image_array = exchange_genes(self.image_array, other.image_array, diff)
            self.reassess_fitness()
            new_fitness = self.fitness
            if prev_fitness > new_fitness:
                self.energy_level += 0.01
            other.children +=1
            self.image_surface = pygame.surfarray.make_surface(np.stack([self.image_array]*3, axis=-1))

    def separation (self, others, weight):
        """ FILL IN THIS METHOD. The goal is to find the velocity
        adjustment, i.e. the amount that we need to add to the
        velocity of our boid to make it move away from all other boids
        that are getting close. To do that, start out by creating an
        0-vector for the velocity adjustment. Then look at every other
        boid (i.e., all boids that are different from the one whose
        velocities we are currently adjusting). If we find another
        boid that gets closer than a certain threshold (e.g., 50
        pixels), then compute the difference between the other boid's
        position and this boid's position and subtract that amount
        from the velocity adjustment.
        """
    
        velocity_adjustment = Vector (0,0)    

        personalSpace = 50

        if len(others) > 1:
            for o in others:
                if o!= self:
                    otherpos = o.p
                    diffvec = o.p.minus(self.p)
                    if diffvec.length() < personalSpace:
                        self.send_genes(o)
                        velocity_adjustment = velocity_adjustment.minus(diffvec)
                        self.flee(o, personalSpace)

        #print velocity_adjustment
        
        self.steering += [velocity_adjustment.times(weight)]

    def separation_adjusted_for_energy (self, others, weight):
        """ FILL IN THIS METHOD. The goal is to find the velocity
        adjustment, i.e. the amount that we need to add to the
        velocity of our boid to make it move away from all other boids
        that are getting close. To do that, start out by creating an
        0-vector for the velocity adjustment. Then look at every other
        boid (i.e., all boids that are different from the one whose
        velocities we are currently adjusting). If we find another
        boid that gets closer than a certain threshold (e.g., 50
        pixels), then compute the difference between the other boid's
        position and this boid's position and subtract that amount
        from the velocity adjustment.
        """
    
        velocity_adjustment = Vector (0,0)    

        personalSpace = 50

        if len(others) > 1:
            for o in others:
                if o!= self:
                    otherpos = o.p
                    diffvec = o.p.minus(self.p)
                    if diffvec.length() < personalSpace:
                        self.send_genes_adjusted_for_energy(o)
                        velocity_adjustment = velocity_adjustment.minus(diffvec)
                        self.flee(o, personalSpace)

        #print velocity_adjustment
        
        self.steering += [velocity_adjustment.times(weight)]


    def align (self, others, weight):
        """ FILL IN THIS METHOD. The goal is to adjust a given boids
        velocity so that it gets more similar to the velocity of the
        other boids in the group. So, calculate the average velocity
        of all other boids. Then calculate the difference between the
        average velocity and our boids velocity.
        """

        velocity_adjustment = Vector (0,0)
        if len(others) > 1:
            for o in others:
                if o!=self:
                    velocity_adjustment = velocity_adjustment.plus(o.v)
            velocity_adjustment.x = velocity_adjustment.x/(len(others) - 1)
            velocity_adjustment.y = velocity_adjustment.y/(len(others) - 1)
                    
                
            

        self.steering += [velocity_adjustment.times(weight)]

    def seek (self, target, weight):
        
        desired_direction = target.p.minus(self.p).normalize()
        max_speed = self.speedlimit.length()
        desired_velocity = desired_direction.times(max_speed)

        self.steering += [desired_velocity.minus(self.v).times(weight)]


    def arrive (self, target, weight):

        target_distance = target.p.minus(self.p).length()
        max_speed = self.speedlimit.length()
        slow_radius = 4 * (target.r + self.r)

        if target_distance > slow_radius:

            self.seek(target, weight)

        else:

            desired_speed = max_speed * (target_distance / slow_radius)
            if desired_speed > max_speed:
                desired_speed = max_speed
            
            desired_direction = target.p.minus(self.p).normalize()
            desired_velocity = desired_direction.times(desired_speed/target_distance)

            self.steering += [desired_velocity.minus(self.v).times(weight)]

    def flee(self, target, flee_radius):
        """
        Causes the BeakBall to flee from the target if within a specified radius.
        If outside the flee radius, it does nothing.
            
        Parameters:
        - target: The target object (another MovingBall or position) to flee from.
        - flee_radius: The distance within which the ball starts to flee.
        """
        to_target = target.p.minus(self.p)
        distance = to_target.length()
            
        if distance < flee_radius:
            desired_direction = to_target.normalize().times(-1)
                
            max_speed = self.speedlimit.length()
            desired_velocity = desired_direction.times(max_speed)
                
            self.steering += [desired_velocity.minus(self.v)]





