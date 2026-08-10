from elements.square import Square

BOARD_LETTERS = ["A", "B", "C", "D", "E", "F", "G", "H"]
PIECES_ORDER = ["rook", "knight", "bishop", "queen", "king", "bishop", "knight","rook"]
class Board:
    def __init__(self,pygame,image,screen):
       self.pygame = pygame
       self.background_image = image
       self.screen = screen
       self.screen_size = 0
       self.board_size = 0
       self.square_size = 0
       self.squares = []
       self.pieces = []

    def draw_board(self):
        self.screen_size = self.screen.get_size()
        self.screen.blit(self.prepare_image(), (0, 0))
        self.board_size = self.screen.get_size()
        self.square_size =  min(self.screen.get_size()) // 8
        rows, cols = (8, 8) # we use 7 because 0 count in programming, so in reality we have the 64 squares
        # squares = [[0]*cols]*rows may be useful in the future
        for x in range(rows): # numbers
            for y in range(cols):  # letters
                number = x + 1
                positionX = y * self.square_size
                positionY = x * self.square_size
                letter = BOARD_LETTERS[y]
                name = letter + str(number) 
                square = Square (name,positionX,positionY, False)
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

