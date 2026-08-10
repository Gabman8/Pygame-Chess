class Piece:
    def __init__(self,color, type, square, positionX, positionY,move_pattern):
        self.color = color
        self.type = type
        self.positionX = positionX
        self.positionY = positionY
        self.square = square
        self.move_pattern = move_pattern
        self.image = f"images/pieces/{self.color}/{self.type}.png"
    
        