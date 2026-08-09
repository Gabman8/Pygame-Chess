import pygame
from screens.main_menu import MainMenu
from screens.game import Game
pygame.init()

SCREEN = pygame.display.set_mode(
    (1920, 1080), pygame.FULLSCREEN
)

pygame.display.set_caption("Chess")
state = "Menu"
FPS = 144

running = True

main_menu = MainMenu (
    pygame,
    SCREEN,
    state
    
)
game = Game (
    pygame,
    SCREEN
)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if state == "Menu":
            state = main_menu.create_menu(event)
        if state == "Game":
            game.create_game()
pygame.quit()

