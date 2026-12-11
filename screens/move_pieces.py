from elements.board import Board
from elements.piece import Piece

def get_square_from_mouse(board, mouse_pos):
    x, y = mouse_pos
    if not board.board_rect.collidepoint(x, y):
        return None

    # Convert the mouse position to a position within the grid.
    grid_x = (x - board.board_rect.left) / board.board_rect.width
    grid_y = (y - board.board_rect.top) / board.board_rect.height

    # Convert the grid position to a square index.
    col = int(grid_x * 8)
    row = int(grid_y * 8)

    return board.get_square(col, row)

#def move_piece(piece, currentSquare, futureSquare):

    piece.move_to(futureSquare)#

def check_movement_pattern(board,piece):

    row = piece.square.row
    col = piece.square.col
    for x in range(8):
        for y in range(8):
            if x == row and y == col:
                if piece.type == "rook":
                    print("rook")
                elif piece.type == "knight":
                    print("knight")
                elif piece.type == "bishop":
                    print("knight")
                elif piece.type == "queen":
                    print("knight")
                elif piece.type == "king":
                    print("knight")
                elif piece.type == "pawn":
                    print("pawn")



            




   
    

