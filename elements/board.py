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
       self.square_size = (0,0)
       self.squares = []
       self.pieces = []

    def draw_board(self):
        self.screen_size = self.screen.get_size()
        self.screen.blit(self.prepare_image(), (0, 0))
        self.board_size = self.background_image.get_size()
        self.square_size =  max(self.board_size) // 8
        print ('SCREEN SIZE ', str(self.screen_size), ' BOARD SIZE ' , str(self.board_size))
        rows, cols = (8, 8) #A chess board is 8x8 = 64 squares

        for x in range(rows): # numbers
            for y in range(cols):  # letters
                number = x + 1
                letter = BOARD_LETTERS[y]
                incrementX, incrementY = self.calculate_borders(x,y,rows,cols)
                if incrementX > 0:
                    finalIntrementX = incrementX
                if incrementY > 0:
                    finalIntrementY = incrementY
                positionX = (y * self.square_size) + finalIntrementX
                positionY = (x * self.square_size) + finalIntrementY
                name = letter + str(number) 
                square = Square (name,positionX,positionY, False)
                self.assign_default_squares(square,number,y)
                self.squares.append(square) 

    def assign_default_squares(self,square, number, y):
        if number == 1 or number == 8:
            square.default_piece = PIECES_ORDER[y]
        elif number == 2 or number == 7:
            square.default_piece = "pawn"
    def calculate_borders(self, x, y,rows,cols):
        #If we get squares in the border we should overcome the invisible border to print the pieces on the board
        addX,addY = 0,0
        if (x-1 not in range(rows)): # First row
            addY = self.square_size * 1.5
            if y-1 not in range(cols): # First row and first col
                addX = self.square_size * 1.6
            '''elif y+1 not in range(cols): # First row and last col
                quantity =self.square_size * 1.1
                addX = -quantity'''
        if (x+1 not in range(rows)): # Last row
            quantity =self.square_size * 1.5
            addY = -quantity
            if y-1 not in range(cols): # Last row row and first col
                addX = self.square_size * 1.5
            '''elif y+1 not in range(cols): # Last row row and last col
                quantity =self.square_size * 1.1
                addX = -quantity'''
        return addX, addY
    
    def prepare_image(self):
        if self.background_image is None:
            return None
        if isinstance(self.background_image, str):
            try:
                self.background_image = self.pygame.image.load(self.background_image)
                self.background_image = self.pygame.transform.scale(self.background_image, self.screen.get_size())
            except Exception as e:
                print("❌ PROBLEM:", e)
        return self.background_image

