
from circleshape import CircleShape
from constants import *
import pygame
from logger import log_event
import random



#create asteroid
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)


    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
       

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20, 50)
            new_radius = self.radius - ASTEROID_MIN_RADIUS 
            new_vector1 = self.velocity.rotate(random_angle)
            new_vector2 = self.velocity.rotate(-random_angle)


            split_asteroid1 = Asteroid(self.position.x,self.position.y,new_radius)
            split_asteroid1.velocity = new_vector1
            split_asteroid1.velocity *= 1.2

            split_asteroid2 = Asteroid(self.position.x,self.position.y,new_radius)
            split_asteroid2.velocity = new_vector2
            split_asteroid2.velocity *= 1.2

                   
         
        
