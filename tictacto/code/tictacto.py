class TicTacToe:
    def __init__(self):
        self.board = [0] * 9
        self.player = 1
        self.ia = 2
        self.moves_count = 0
    
    def display(self):
        print("\n")
        for i in range(3):
            row = []
            for j in range(3):
                cell = self.board[i * 3 + j]
                if cell == 0:
                    row.append(str(i * 3 + j + 1))
                elif cell == 1:
                    row.append("X")
                else:
                    row.append("O")
            print(f" {row[0]} | {row[1]} | {row[2]} ")
            if i < 2:
                print("-----------")
        print("\n")
    
    def is_winner(self, player):
        winning_combos = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6],
        ]
        
        for combo in winning_combos:
            if all(self.board[i] == player for i in combo):
                return True
        return False
    
    def is_board_full(self):
        return all(cell != 0 for cell in self.board)
    
    def get_available_moves(self):
        return [i for i in range(9) if self.board[i] == 0]
    
    def evaluate(self):
        if self.is_winner(self.ia):
            return 10
        elif self.is_winner(self.player):
            return -10
        else:
            return 0
    
    def minimax(self, depth, is_maximizing, alpha=-float('inf'), beta=float('inf')):
        score = self.evaluate()
        
        if score == 10:
            return 10 - depth
        elif score == -10:
            return -10 + depth
        elif self.is_board_full():
            return 0
        
        if is_maximizing:
            max_score = -float('inf')
            for move in self.get_available_moves():
                self.board[move] = self.ia
                score = self.minimax(depth + 1, False, alpha, beta)
                self.board[move] = 0
                
                max_score = max(max_score, score)
                alpha = max(alpha, score)
                if beta <= alpha:
                    break
            return max_score
        else:
            min_score = float('inf')
            for move in self.get_available_moves():
                self.board[move] = self.player
                score = self.minimax(depth + 1, True, alpha, beta)
                self.board[move] = 0
                
                min_score = min(min_score, score)
                beta = min(beta, score)
                if beta <= alpha:
                    break
            return min_score
    
    def get_best_move(self):
        best_score = -float('inf')
        best_move = None
        
        for move in self.get_available_moves():
            self.board[move] = self.ia
            score = self.minimax(0, False)
            self.board[move] = 0
            
            if score > best_score:
                best_score = score
                best_move = move
        
        return best_move
    
    def player_move(self, position):
        if position < 1 or position > 9:
            print("Position invalide!")
            return False
        
        idx = position - 1
        if self.board[idx] != 0:
            print("Case deja occupee!")
            return False
        
        self.board[idx] = self.player
        self.moves_count += 1
        return True
    
    def ia_move(self):
        print("L'IA reflechit...")
        move = self.get_best_move()
        self.board[move] = self.ia
        self.moves_count += 1
        return move + 1
    
    def play(self):
        print("=" * 40)
        print("TIC TAC TOE - IA MINIMAX")
        print("=" * 40)
        print("Vous jouez X, l'IA joue O")
        print("Entrez un numero 1-9 pour jouer")
        print()
        
        while True:
            self.display()
            
            while True:
                try:
                    pos = int(input("Votre coup (1-9): "))
                    if self.player_move(pos):
                        break
                except ValueError:
                    print("Entrez un nombre!")
            
            self.display()
            
            if self.is_winner(self.player):
                print("Vous avez gagne!")
                return
            
            if self.is_board_full():
                print("Egalite!")
                return
            
            ia_pos = self.ia_move()
            print(f"L'IA a joue en position {ia_pos}")
            self.display()
            
            if self.is_winner(self.ia):
                print("L'IA a gagne!")
                return
            
            if self.is_board_full():
                print("Egalite!")
                return

if __name__ == "__main__":
    game = TicTacToe()
    game.play()
