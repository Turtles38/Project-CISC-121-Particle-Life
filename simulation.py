import math
import random

from config import (SIM_WIDTH, SIM_HEIGHT, NUM_TYPES, RADIUS_MAX, BETA, FRICTION, FORCE_MAGNITUDE)

class Particle:
    def __init__(self, x, y, ptype):
        self.x = x
        self.y = y
        self.vx = 0
        self.vy = 0
        self.ptype = ptype

class Simulation:
    def __init__(self, num_particles):
        self.particles = []
        self.matrix = self.random_matrix()
        for i in range(num_particles):
            self.add_particle()

    
    def random_matrix(self):
        """ generates a matrix of NUM_TYPES X NUM_TYPES size, it has random values between -1 and 1
        which creates a matrix of particles that have attraction (+) and repulsion (-) with each other, where
        the magnitude of the value indicates strength"""

        matrix = []
        for i in range(NUM_TYPES):
            matrix.append([])
        for i in range(len(matrix)):
            for j in range(NUM_TYPES):
                matrix[i].append(random.uniform(-1,1))
        return matrix

    def randomize_matrix(self):
        """This definition just stores the grid values, while random_matrix creates the matrix"""
        self.matrix = self.random_matrix()

    def add_particle(self):
        """add a particle to a random posistion with a random colour"""
        x = random.uniform(0, SIM_WIDTH)
        y = random.uniform(0, SIM_HEIGHT)
        ptype = random.randint(0, NUM_TYPES - 1)
        self.particles.append(Particle(x, y, ptype))

    def adjust_particle_count(self, n):
        """Grow or shrink particle count to make it so when the user uses the slider, it does not reset the
        simulion to adjust the particle count"""
        while n > len(self.particles):
            self.add_particle()
        while n < len(self.particles):
            self.particles.pop()

    def reset(self):
        """randomly change all posistions of particles and set their speeds back to 0"""
        for p in self.particles:
            p.x = random.uniform(0, SIM_WIDTH)
            p.y = random.uniform(0, SIM_HEIGHT)
            p.vx = 0
            p.vy = 0

    def force(self, r, a):
        if r < BETA:
            """BETA is a quotient of the minimum distance and the max radius and r is the quotient of the distance
            between particles and the max radius where the force is insignificant.
            when dist = max radius, then r/max radius = 1, anything more than that the force should be 0.
            If the particles are too close and need to be pushed away from each other 
            r/BETA - 1, is arbitraiy but it will always be less than zero when r < Beta, meaning repulsion"""
            return r/BETA - 1
        elif r < 1:
            """distance from middle divided by half width gives 0 to 1, subtracting from 1 peaks at middle, scaled by a(matrix value)"""
            middle = (1+BETA)/2
            half_width = (1-BETA)/2
            return a*(1-abs(r-middle)/half_width)
        else:
            return 0

    def update(self):
        """this definition will advance the simulation by 1 frame"""
        HALF_WIDTH = SIM_WIDTH/2
        HALF_HEIGHT = SIM_HEIGHT/2

        """reset the forces each frame so they can be updated"""
        for p in self.particles:
            fx = 0
            fy = 0
            """find all the distances between each particle, skip over it, if it is checking the distance between itself"""
            for q in self.particles:
                if q is p:
                    continue
                dx = q.x - p.x
                dy = q.y - p.y

                """when particles hit borders, they will swap to the other side, so if statements are needed to make the distance value work through the borders"""
                if dx > HALF_WIDTH:
                    dx -= SIM_WIDTH
                elif dx < -HALF_WIDTH:
                    dx += SIM_WIDTH
                if dy > HALF_HEIGHT:
                    dy -= SIM_HEIGHT
                elif dy < -HALF_HEIGHT:
                    dy += SIM_HEIGHT             

                distance = math.sqrt(dx**2 + dy**2)
                """if distance == 0, division by zero happens, which is not good, and if distance is > RADIUS_MAX, it should have no effect on other particles"""
                if distance == 0 or distance > RADIUS_MAX:
                    continue

                """the first input is r which is distance/RADIUS_MAX, then the a value is the value of the matrix
                for particle p and q (their own unique + or - attraction value)"""
                f = self.force(distance/RADIUS_MAX, self.matrix[p.ptype][q.ptype])

                """to find the horizontal and vertical components, fx=fcos(theta), fy=fsin(theta), where cos = adj/hyp = dx/distance, and sin = opp/hyp = dy/distance
                so fx=dx/distance and fy=dy/distance"""
                fx += (dx/distance)*f
                fy += (dy/distance)*f

                """a friction or slowing factor needs to be applied to the particles, or they will keep building speed and it will be way too chaotic"""
            p.vx = (p.vx)*FRICTION + (fx)*FORCE_MAGNITUDE
            p.vy = (p.vy)*FRICTION + (fy)*FORCE_MAGNITUDE

        for p in self.particles:
            """there is code above that changes distance when particles cross a border, but the particle also needs to move to that new border
            as pixels cannot be outside of the border, so by taking the mod, if the border is like 800 pixels, and the particle is at 825, then 801 % 800 = 1, resetting postion on the other side
            Also vx and vy are speeds but per 1 frame, as update is for updating 1 frame, so they can be added to position"""
            p.x = (p.x + p.vx) % SIM_WIDTH
            p.y = (p.y + p.vy) % SIM_HEIGHT




    

    
        