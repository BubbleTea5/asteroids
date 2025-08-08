# this allows us to use code from
# the open-source pygame library
# throughout this file
import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField

def main():
    # initializes pygame, tells computer to prepare peripherals for game
    pygame.init()
    # turns the screen into a Surface type (screen.Surface)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # creates clock object
    clock = pygame.time.Clock()
    dt = 0

    # creating the groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()

    # assigning groups to the each class, this step has to come after the groups are created
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)

    player = Player((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2))
    asteroid_field = AsteroidField()

    # game loop starts, everything before is initialisation code
    while True:
        # enables close button
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        # sceen.fill works because screen is set to a Surface type earlier    
        screen.fill("black")

        # draws the player on the screen
        for object in drawable:
            object.draw(screen)

        updatable.update(dt)

        # flip at the end because you want to draw everything before you 'flip'
        pygame.display.flip()

        # .tick() will run even if it's assigne to a variable
        dt = clock.tick(60) / 1000

    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
