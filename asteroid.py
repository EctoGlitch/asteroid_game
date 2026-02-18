import pygame
import random
from logger import log_state, log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def rotate(self, dt):
        self.rotation += self.velocity * dt

    def split(self):
        if self.radius == ASTEROID_MIN_RADIUS:
            self.kill()
            return

        log_event("asteroid_split")
        rand_angle = random.uniform(20, 50)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid1.velocity = self.velocity * 1.2 + pygame.Vector2(1, 0).rotate(rand_angle * 1.2) * 50
        asteroid2.velocity = self.velocity * 1.2 + pygame.Vector2(1, 0).rotate(-rand_angle * 1.2) * 50
        
        asteroid1.add(self.groups())
        asteroid2.add(self.groups())
        self.kill()


        
