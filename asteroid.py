from typing import override
import constants

import pygame
import circleshape
import logger
import random

class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    @override
    def draw(self, screen):
        pygame.draw.circle(screen, "white", (self.position), self.radius, constants.LINE_WIDTH)
        
    @override
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        
        logger.log_event("asteroid_split")

        angle = random.uniform(20,50)
        new_radius = self.radius - constants.ASTEROID_MIN_RADIUS

        v1 = self.velocity.rotate(angle)
        v2 = self.velocity.rotate(-angle)

        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a2 = Asteroid(self.position.x, self.position.y, new_radius)

        a1.velocity = v1 * 1.2
        a2.velocity = v2 * 1.2
