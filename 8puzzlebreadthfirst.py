from enum import Enum

class Board:
    def __init__(self, board: list[int], depth: int):
        self.board = board
        self.depth = depth
        self.empty_square_position = self.get_empty_square_index()

    def get_empty_square_index(self):
        for i, square in enumerate(self.board):
            if square == 0:
                return i
            
    def move_empty_square(self, move: str):
        if move == Moves.Up.value:
            self.board[self.empty_square_position], self.board[self.empty_square_position - 3] = self.board[self.empty_square_position - 3], self.board[self.empty_square_position]
        if move == Moves.Down.value:
            self.board[self.empty_square_position], self.board[self.empty_square_position + 3] = self.board[self.empty_square_position + 3], self.board[self.empty_square_position]
        if move == Moves.Right.value:
            self.board[self.empty_square_position], self.board[self.empty_square_position + 1] = self.board[self.empty_square_position + 1], self.board[self.empty_square_position]
        if move == Moves.Left.value:
            self.board[self.empty_square_position], self.board[self.empty_square_position - 1] = self.board[self.empty_square_position - 1], self.board[self.empty_square_position]
        

starting_board = [
    1, 0, 3,
    4, 2, 6,
    7, 5, 8
]

initial_board = Board(board= starting_board, depth= 0)
visited_boards: list[Board] = [initial_board]
goal_board = [
    1, 2, 3,
    4, 5, 6,
    7, 8, 0
]
goal_matched = False
depth = 0
class Moves(Enum):
    Up = "up"
    Down = "down"
    Right = "right"
    Left = "left"

def get_all_possible_moves(board: list[int]) -> list[str]:

    possible_moves = []

    for i, square in enumerate(board):
        empty_square = (square == 0)

        if empty_square:
            if i + 3 <= 8:
                possible_moves.append(Moves.Down.value)
            if i - 3 >= 0:
                possible_moves.append(Moves.Up.value)
            if i == 0 or i == 3 or i == 6:
                possible_moves.append(Moves.Right.value)
            if i == 2 or i == 5 or i == 8:
                possible_moves.append(Moves.Left.value)
            if i == 1 or i == 4 or i == 7:
                possible_moves.append(Moves.Right.value)
                possible_moves.append(Moves.Left.value)
            break
    return possible_moves
   

def breadth_search(board: Board, depth: int, goal_matched: bool):
    depth = depth + 1
    possible_moves: list[str] = get_all_possible_moves(board= board.board)
    this_depths_boards: list[Board] = []

    for _, move in enumerate(possible_moves):
        
        new_board = Board(board= board.board.copy(), depth= depth)
        board_is_visited = False

        new_board.move_empty_square(move= move)
        
        for _, visited_board in enumerate(visited_boards):
            if new_board.board == visited_board.board:
                board_is_visited = True
                break

        if board_is_visited:
            continue
        
        if new_board.board == goal_board:
            goal_matched = True
            print("----GOAL FOUND----")
            print(f"Depth = {board.depth}")
            count_to_new_line = 0
            for _, square in enumerate(new_board.board):
                count_to_new_line+= 1
                print(square, end= " ")
                if count_to_new_line == 3:
                    count_to_new_line = 0
                    print("")
            print("------------------")

        visited_boards.append(new_board)
        this_depths_boards.append(new_board)

    if goal_matched == False and depth < 3:
        for _, board in enumerate(this_depths_boards):
            breadth_search(board= board, depth= depth, goal_matched= goal_matched)

def print_results():
    for _, board in enumerate(visited_boards):
        print("------------------")
        print(f"Depth = {board.depth}")
        count_to_new_line = 0
        for _, square in enumerate(board.board):
            count_to_new_line+= 1
            print(square, end= " ")
            if count_to_new_line == 3:
                count_to_new_line = 0
                print("")

breadth_search(board=initial_board, depth=depth, goal_matched= goal_matched)
print_results()
