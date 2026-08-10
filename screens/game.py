from elements.board import Board
from elements.piece import Piece
from elements.square import Square

NUMBER_OF_PIECES = 16 #Number of pieces per color
class Game:
    def __init__(self, pygame,screen):
        self.pygame = pygame
        self.screen = screen
    def create_game(self):
        board_image = 'images/chess_board.png'
        board = Board(self.pygame,board_image,self.screen )
        board.draw_board()
        if board.squares:
            pieces = []
            for square in board.squares: # loop to print the pieces in each square
                type = square.default_piece
                if type != "Empty":
                     #  to print the pieces in the middle of the square we divide the coordinates by 2
                    positionX = square.positionX / 2
                    positionY = square.positionY / 2
                    squareNam = square.squareName
                    color = self.assign_piece_color(pieces)
                    piece = Piece(
                        color, 
                        type,
                        squareNam,
                        positionX,
                        positionY,
                        "Forward"
                    )
                self.print_piece(board,piece)
                pieces.append(piece)
            board.pieces = pieces

    def assign_piece_color(self,pieces):
        white_pieces = 0
        if len(pieces) > 0:
            for piece in pieces:
                if piece.color == "white":
                    white_pieces +=1    
        return "black" if white_pieces >= NUMBER_OF_PIECES else "white"  
    def print_piece(self,board,piece):
        image= self.prepare_image(board, piece.image)
        self.screen.blit(image, (piece.positionX, piece.positionY ))
    def prepare_image(self,board,image):
        if image is None:
            return None
        if isinstance(image, str):
            finalImage = self.pygame.image.load(image).convert()
        return self.pygame.transform.scale(finalImage, (board.square_size / 2, board.square_size / 1.5 ) )



    



                
                

            
       



        