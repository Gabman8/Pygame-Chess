class Square:
    def __init__(self, squareName, positionX=0, positionY=0, isOccupied=False, row=None, col=None):
        self.squareName = squareName
        self.positionX = positionX
        self.positionY = positionY
        self.isOccupied = isOccupied
        self.row = row
        self.col = col
        self.piece = None

    def occupy(self, piece):
        if self.isOccupied:
            raise ValueError(f"Square {self.squareName} is already occupied")
        self.piece = piece
        self.isOccupied = True

    def clear(self):
        piece = self.piece
        self.piece = None
        self.isOccupied = False
        return piece
