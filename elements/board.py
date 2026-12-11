from elements.square import Square


class Board:
    # The image has transparent padding around the wooden frame. After
    # cropping that padding, the playable grid starts just inside the frame.
    GRID_LEFT = 0.045
    GRID_TOP = 0.045
    GRID_RIGHT = 0.955
    GRID_BOTTOM = 0.955

    def __init__(self, pygame, image, screen):
        self.pygame = pygame
        self.background_path = image
        background = pygame.image.load(image).convert_alpha()
        artwork_bounds = background.get_bounding_rect(min_alpha=1)
        self.background_image = background.subsurface(artwork_bounds).copy()
        self.screen = screen
        self.square_size = 1
        self.piece_size = 1
        self.board_rect = pygame.Rect(0, 0, 1, 1)
        self.grid_rect = pygame.Rect(0, 0, 1, 1)
        self.squares = []
        self.squares_by_name = {}
        self._create_squares()

    def _create_squares(self):
        files = "ABCDEFGH"
        for row in range(8):
            for col, file_name in enumerate(files):
                name = f"{file_name}{8 - row}"
                square = Square(name, row=row, col=col)
                self.squares.append(square)
                self.squares_by_name[name] = square

    def get_square(self, col, row):
        if not (0 <= col < 8 and 0 <= row < 8):
            raise IndexError("Board coordinates must be between 0 and 7")
        return self.squares[row * 8 + col]

    def get_square_by_name(self, name):
        return self.squares_by_name[name.upper()]

    def draw_board(self):
        screen_width, screen_height = self.screen.get_size()
        self.screen.fill((24, 24, 24))

        # Preserve the artwork's square aspect ratio and leave a small margin
        # around it, regardless of the window's shape.
        side = max(1, min(screen_width, screen_height) - 32)
        x = (screen_width - side) // 2
        y = (screen_height - side) // 2
        self.board_rect = self.pygame.Rect(x, y, side, side)
        scaled = self.pygame.transform.smoothscale(self.background_image, (side, side))
        self.screen.blit(scaled, self.board_rect)

        left = x + round(side * self.GRID_LEFT)
        top = y + round(side * self.GRID_TOP)
        right = x + round(side * self.GRID_RIGHT)
        bottom = y + round(side * self.GRID_BOTTOM)
        self.grid_rect = self.pygame.Rect(left, top, right - left, bottom - top)
        self.square_size = self.grid_rect.width / 8
        self.piece_size = max(1, round(self.square_size * 0.78))
        for square in self.squares:
            square.positionX, square.positionY = self.square_center(square.col, square.row)

    def square_center(self, col, row):
        return (
            round(self.grid_rect.left + (col + 0.5) * self.square_size),
            round(self.grid_rect.top + (row + 0.5) * self.square_size),
        )
