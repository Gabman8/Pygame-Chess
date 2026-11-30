import pygame
from screens.game import Game


pygame.init()

# Start at 90% of the active display, with a practical minimum for small
# screens. The resizable window can then be moved between displays freely.
display_info = pygame.display.Info()
screen_width = max(800, round(display_info.current_w * 0.9))
screen_height = max(600, round(display_info.current_h * 0.9))
screen = pygame.display.set_mode((screen_width, screen_height), pygame.RESIZABLE)
pygame.display.set_caption("Chess")

game = Game(pygame, screen)
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.VIDEORESIZE:
            screen = pygame.display.set_mode(event.size, pygame.RESIZABLE)
            game.set_screen(screen)

    game.create_game()
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
