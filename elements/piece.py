class Piece:
    def __init__(self, color, type, square, move_pattern):
        self.color = color
        self.type = type
        self.square = square
        self.move_pattern = move_pattern
        self.image = f"images/pieces/{self.color}/{self.type}.png"
        square.occupy(self)

    @property
    def positionX(self):
        """Board column, retained as a convenient coordinate alias."""
        return self.square.col

    @property
    def positionY(self):
        """Board row, retained as a convenient coordinate alias."""
        return self.square.row

    def move_to(self, destination):
        if destination.isOccupied:
            raise ValueError(f"Square {destination.squareName} is already occupied")
        self.square.clear()
        self.square = destination
        destination.occupy(self)

