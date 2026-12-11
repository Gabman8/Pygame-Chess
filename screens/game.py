from elements.board import Board
from elements.piece import Piece


class Game:
    def __init__(self, pygame, screen):
        self.pygame = pygame
        self.screen = screen
        self.board = Board(pygame, "images/chess_board.png", screen)
        self.pieces = self._make_pieces()
        self._source_images = {}
        self._scaled_images = {}
        for piece in self.pieces:
            if piece.image not in self._source_images:
                source = pygame.image.load(piece.image).convert_alpha()
                visible_bounds = source.get_bounding_rect(min_alpha=1)
                self._source_images[piece.image] = source.subsurface(visible_bounds).copy()

    def _make_pieces(self):
        pieces = []
        order = ["rook", "knight", "bishop", "queen", "king", "bishop", "knight", "rook"]
        for color, back_rank, pawn_rank in (("black", 0, 1), ("white", 7, 6)):
            for col, piece_type in enumerate(order):
                square = self.board.get_square(col, back_rank)
                pieces.append(Piece(color, piece_type, square, "Forward"))
            for col in range(8):
                square = self.board.get_square(col, pawn_rank)
                pieces.append(Piece(color, "pawn", square, "Forward"))
        return pieces

    def set_screen(self, screen):
        self.screen = screen
        self.board.screen = screen

    def create_game(self):
        self.board.draw_board()
        for piece in self.pieces:
            self.print_piece(piece)

    def print_piece(self, piece):
        cache_key = (piece.image, self.board.piece_size)
        image = self._scaled_images.get(cache_key)
        if image is None:
            source = self._source_images[piece.image]
            source_width, source_height = source.get_size()
            scale = self.board.piece_size / max(source_width, source_height)
            target_size = (
                max(1, round(source_width * scale)),
                max(1, round(source_height * scale)),
            )
            image = self.pygame.transform.smoothscale(
                source, target_size
            )
            self._scaled_images[cache_key] = image
        center = (piece.square.positionX, piece.square.positionY)
        self.screen.blit(image, image.get_rect(center=center))

    def move_piece(self,piece):
        
        piece.move_to(futureSquare)
