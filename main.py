import pygame
pygame.init()

SCREEN = pygame.display.set_mode(
    pygame.FULLSCREEN
)

BOARD_IMAGE = 'images/chess_board.png'
pygame.display.set_caption("Chess")

FPS = 144