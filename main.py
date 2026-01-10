from logger import log_state
for event in pygame.event.get():
    if event.type == pygame.QUIT:
        return
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
import pygame
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
while True:
    log_state()
    screen.fill("black")
    display.flip()
def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

if __name__ == "__main__": 
    main()
