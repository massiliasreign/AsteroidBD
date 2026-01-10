from player import Player
from logger import log_state
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
import pygame

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    clock = pygame.time.Clock()
    dt = 0
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        player.draw(screen)
        pygame.display.flip()
        ms = clock.tick(60)
        dt = ms / 1000
        print(dt)

if __name__ == "__main__": 
    main()


