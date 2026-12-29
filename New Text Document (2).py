class IndianUltimateSpicyChickenHeadCurryChessPiece:
    def __init__(self, name, color, position):
        self.name = name
        self.color = color
        self.position = position
        self.has_moved = False

    def move(self, new_position):
        if self.is_valid_move(new_position):
            self.postion = new_position
            self.has_moved = True
            return True

        return False
        

    def is_valid_move(self, new_position):
        raise NotImplementedError


class Board:
    def __init__(self):
        self.grid = [[None for _ in range(8)] for _ in range(8)]
        
class Pawn(IndianUltimateSpicyChickenHeadCurryChessPiece):
    def is_valid_move(self, new_position):
        row, col = self.position # moving up/down = changing row | moving sideways = changing col
        new_row, new_col = new_position

        direction = 1 if self.color == "white" else -1

        row_change = new_row - row
        col_change = new_col - col

        if row_change == direction and col_change == 0:
            return True

        if row_change == 2 * direction and col_change == 0:
            if not self.has_moved:
                return True

        return False
            


pawn = Pawn("Pawn", "white", (1,4))

print(pawn.is_valid_move((4,4)))