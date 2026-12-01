import pygame
pygame.init()

def new_func():
    screen = pygame.display.set_mode((400, 300))
    return screen

screen = new_func()
done = False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.draw.rect(screen, (0, 125, 255),
            pygame.Rect(30, 30, 60, 60))
            
            pygame.display.flip()
            