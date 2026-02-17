import pygame

from logger import log_state
from constants import SCREEN_WIDTH, SCREEN_HEIGHT

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    version =  pygame.version.ver
    print( f"Starting Asteroids with pygame version: {version}" )
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


    clock = pygame.time.Clock()
    dt = 0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return

    while True:
        screen.fill("black")
        log_state()
        pygame.display.flip()
        clock.tick(60)
        dt = clock.tick(60) / 1000
        print(dt)
    

    


if __name__ == "__main__":
    main()
