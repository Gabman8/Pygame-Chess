from elements.square import Square
import json

BOARD_LETTERS = ["A", "B", "C", "D", "E", "F", "G", "H"]
PIECES_ORDER = ["rook", "knight", "bishop", "queen", "king", "bishop", "knight","rook"]
class Board:
    def __init__(self,pygame,image,screen):
       self.pygame = pygame
       self.background_image = image
       self.screen = screen
       self.screen_size = (0,0)
       self.board_size = (0,0)
       self.square_size_x = 0
       self.square_size_y = 0
       self.squares = []
       self.pieces = []

    def draw_board(self):
        self.screen_size = self.screen.get_size()
        self.screen.blit(self.prepare_image(), (0, 0))
        self.board_size = self.background_image.get_size()
        self.square_size_x =  self.board_size.w // 8
        self.square_size_y = self.board_size.height // 8 
        print ('SCREEN SIZE ', str(self.screen_size), ' BOARD SIZE ' , str(self.board_size))
        print ('SQUARE SIEZE X', self.square_size_x, 'SQUARE SIZE Y ', self.square_size_y)
        rows, cols = (8, 8) #A chess board is 8x8 = 64 squares

        for x in range(rows): # numbers
            for y in range(cols):  # letters
                number = x + 1
                letter = BOARD_LETTERS[y]
                squareX = y * self.square_size_x 
                squareY = x * self.square_size_y
                positionX = squareX - (self.square_size_x / 2)
                positionY = squareY - (self.square_size_y / 2)
                name = letter + str(number) 
                square = Square (name,positionX,positionY, False)
                self.assign_default_squares(square,number,y)
                self.squares.append(square) 

    def assign_default_squares(self,square, number, y):
        if number == 1 or number == 8:
            square.default_piece = PIECES_ORDER[y]
        elif number == 2 or number == 7:
            square.default_piece = "pawn"

    def trim_image_borders(self,image):
        pixel_rect = image.get_bounding_rect()
        trimmed_surface = self.pygame.Surface(pixel_rect.size, self.pygame.SRCALPHA)
        trimmed_surface.blit(image, (0, 0), pixel_rect)
        return trimmed_surface
    def prepare_image(self):
        if self.background_image is None:
            return None
        if isinstance(self.background_image, str):
            try:
                self.background_image = self.pygame.image.load(self.background_image)
                self.background_image = self.pygame.transform.scale(self.background_image, self.screen.get_size())
                self.background_image = self.trim_image_borders(self.background_image)
            except Exception as e:
                print("❌ PROBLEM:", e)
        return self.background_image

