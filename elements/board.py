import numpy as np
from elements.square import Square
BOARD_LETTERS = ["A", "B", "C", "D", "E", "F", "G", "H"]
PIECES_ORDER = ["rook", "knight", "bishop", "queen", "king", "bishop", "knight","rook"]
class Board:
    def __init__(self,pygame,image,screen):
       self.pygame = pygame
       self.background_image = image
       self.screen = screen
       self.board_size = 0
       self.square_size = 0
       self.squares = []
       self.pieces = []

    def draw_board(self):
        image = self.screen.blit(self.prepare_image(), (0, 0))
        self.board_size = self.pygame.Surface.get_size() 
        self.square_size =  self.board_size / 8
        image.get_size()
        rows, cols = (7, 7) # we use 7 because 0 count in programming, so in reality we have the 64 squares
        # squares = [[0]*cols]*rows may be useful in the future

        position = {"X": 0,"Y": 0}
        for x in range(rows): # numbers
            number = x
            position["X"] += self.square_size 
            for y in range(cols):  # letters
                position["Y"] += self.square_size
                letter = BOARD_LETTERS[y]
                name = letter + number 
                square = Square (name,position["X"],position["Y"], False)
                self.assign_default_squares(square,number,y)
                self.squares.append(square)

    def assign_default_squares(self,square, number, y):
        if number == 1 or number == 7:
            square.default_piece = PIECES_ORDER[y]
        elif number == 2 or number == 6:
            square.default_piece = "pawn"

    def prepare_image(self):
        if self.background_image is None:
            return None
        if isinstance(self.background_image, str):
            self.background_image = self.pygame.image.load(self.background_image).convert()
        return self.pygame.transform.scale(self.background_image, self.screen.get_size())

