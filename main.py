import pygame 
from screens.main_menu import MainMenu
from screens.game import Game
pygame.init()

SCREEN = pygame.display.set_mode(
    (1800, 1500)
)

pygame.display.set_caption("Chess")
state = "Game"
FPS = 144
clock = pygame.time.Clock()

running = True

main_menu = MainMenu (
    pygame,
    SCREEN
    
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
    pygame.display.update()
    clock.tick(FPS)
pygame.quit()

