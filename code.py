import copy
import math
from interfaces import Board, Strategy, Token, IllegalMove
from typing import Iterable

class Ni3maStrategy(Strategy):
    
    def __init__(self):
        self.max_depth = 5

    def authors(self) -> str:
        return "Ouni Nour, Ben Ali Ouhamma Leïla"

    def play(self, current_board: Board, my_token: Token) -> int:
        self.my_token = my_token
        self.opponent_token = Token.RED if my_token == Token.YELLOW else Token.YELLOW
        center = current_board.width // 2
        self.best_move = None

        for depth in range(1, self.max_depth + 1):
            score, move = self._minimax(current_board, depth, True, -math.inf, math.inf)
            if move is not None:
                self.best_move = move

        return self.best_move if self.best_move is not None else center
    
    def _minimax(self, current_board: Board, depth: int, maximizing: bool,
                 alpha: float, beta: float) -> tuple[float, int | None]:

        if depth == 0 or self._is_terminal(current_board):
            return self.evaluate(current_board), None
        
        valid_moves = [c for c in range(current_board.width) if Token.EMPTY in current_board.column(c)]
        if not valid_moves:
            return self.evaluate(current_board), None
        center = current_board.width // 2
        valid_moves.sort(key=lambda c: abs(c - center))

        best_move = valid_moves[0]

        if maximizing:
            value = -math.inf
            for move in valid_moves:
                new_board = copy.deepcopy(current_board)
                try:
                    new_board.play(move, self.my_token)
                except IllegalMove:
                    continue

                eval_score, _ = self._minimax(new_board, depth - 1, False, alpha, beta)

                if eval_score > value:
                    value, best_move = eval_score, move

                alpha = max(alpha, value)
                if alpha >= beta:
                    break
            return value, best_move
        else:
            value = math.inf
            for move in valid_moves:
                new_board = copy.deepcopy(current_board)
                try:
                    new_board.play(move, self.opponent_token)
                except IllegalMove:
                    continue

                eval_score, _ = self._minimax(new_board, depth - 1, True, alpha, beta)

                if eval_score < value:
                    value, best_move = eval_score, move

                beta = min(beta, value)
                if alpha >= beta:
                    break
            return value, best_move
                
    def _is_winning_board(self, current_board: Board, token: Token) -> bool:
        n = current_board.to_win
        for seq in self._board_lines(current_board):
            for i in range(len(seq) - n + 1):
                if all(token == seq[i + j] for j in range(n)):
                    return True
        return False

    def _is_terminal(self, current_board: Board) -> bool:
        for token in (self.my_token, self.opponent_token):
            if self._is_winning_board(current_board, token):
                return True

        for c in range(current_board.width):
            if Token.EMPTY in current_board.column(c):
                return False
        return True

    def _board_lines(self, current_board: Board) -> Iterable[list[Token]]:
        for r in range(current_board.height):
            yield current_board.line(r)

        for c in range(current_board.width):
            yield current_board.column(c)

        for diag in current_board.diagonals():
            yield diag

    def evaluate(self, current_board: Board) -> float:
        score = 0

        for line in self._board_lines(current_board):
            for seq in self._sequences(line, current_board.to_win):
                my_score = seq.count(self.my_token)
                opponent_score = seq.count(self.opponent_token)
                empty_count = seq.count(Token.EMPTY)

                if my_score == current_board.to_win:
                    return math.inf
                if opponent_score == current_board.to_win:
                    return -math.inf

                if my_score == current_board.to_win - 1 and empty_count == 1:
                    score += 100
                elif my_score == current_board.to_win - 2 and empty_count == 2:
                    score += 10

                if opponent_score == current_board.to_win - 1 and empty_count == 1:
                    score -= 80

        return score

    def _sequences(self, line: list[Token], n: int) -> Iterable[list[Token]]:
        for i in range(len(line) - n + 1):
            yield line[i:i + n]

    






    
    
    
    


        