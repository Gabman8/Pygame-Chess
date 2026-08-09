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
        board = Board(board_image)
        board.draw_board()
        if board.squares:
            pieces = []
            for square in board.squares: # loop to print the pieces in each square
                #  to print the pieces in the middle of the square we divide the coordinates by 2
                positionX = square.positionX / 2
                positionY = square.positionY / 2
                square = square.squareName
                color = self.assign_piece_color(pieces)
                type = square.default_piece
                piece = Piece(
                    color, 
                    type,
                    positionX,
                    positionY,
                    square
                )
                self.print_piece(piece)
                pieces.append(piece)
            board.pieces = pieces

    def assign_piece_color(pieces):
        white_pieces = 0
        if len(pieces) > 0:
            for piece in pieces:
                if piece.color == "white":
                    white_pieces +=1    
        return "black" if white_pieces >= NUMBER_OF_PIECES else "white"  
    def print_piece(self,piece):
        self.screen.blit(piece.image, (piece.positionX, piece.positionY ))



    



                
                

            
       



        