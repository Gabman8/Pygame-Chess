class Square:
    def __init__(self, squareName, positionX, positionY, isOccupied):
        self.squareName = squareName
        self.positionX = positionX
        self.positionY = positionY
        self.default_piece = "Empty"
        self.isOccupied = isOccupied