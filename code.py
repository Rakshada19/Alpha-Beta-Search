import math
import time
from collections import deque
# Import specific utility for Google Colab/Jupyter Notebooks
from IPython.display import clear_output 

# --- Global Counters for Alpha-Beta Pruning Analysis ---
NODES_PRUNED = 0
NODES_VISITED = 0

# ====================================================
# 1. Utility Functions
# ====================================================

def print_board(board):
    """Prints the Tic-Tac-Toe board clearly."""
    # Clears the previous output in Colab for a clean display
    clear_output(wait=True) 
    print("--- Alpha-Beta Tic-Tac-Toe ---")
    print("  0 1 2")
    for i, row in enumerate(board):
        print(f"{i} {' '.join(row)}")
    print("-" * 14)

def check_win(board, player):
    """Checks if the given player ('X' or 'O') has won."""
    # Check rows, columns
    for i in range(3):
        if all(board[i][j] == player for j in range(3)): return True # Row
        if all(board[j][i] == player for j in range(3)): return True # Column
    
    # Check diagonals
    if all(board[i][i] == player for i in range(3)): return True # Main diagonal
    if all(board[i][2 - i] == player for i in range(3)): return True # Anti-diagonal
    
    return False

def is_terminal(board):
    """Checks if the game has ended (win or draw)."""
    # Win or Loss
    if check_win(board, 'X') or check_win(board, 'O'):
        return True
    # Draw (board is full)
    return all(cell != ' ' for row in board for cell in row)

def get_empty_cells(board):
    """Returns a list of (row, col) coordinates for empty cells."""
    return [(r, c) for r in range(3) for c in range(3) if board[r][c] == ' ']

# ====================================================
# 2. Alpha-Beta Search Implementation
# ====================================================

def minimax_alpha_beta(board, depth, is_maximizing, alpha, beta):
    """
    Minimax function with Alpha-Beta Pruning.
    Returns the optimal score for the current board state.
    """
    global NODES_VISITED, NODES_PRUNED
    NODES_VISITED += 1

    # Base Case: Terminal state reached (Win/Loss/Draw)
    if is_terminal(board):
        if check_win(board, 'X'):    # 'X' is the AI (Maximizing player)
            # Higher score for quicker wins (less depth)
            return 10 - depth 
        elif check_win(board, 'O'):  # 'O' is the Human (Minimizing player)
            # Lower score for quicker losses
            return depth - 10 
        else: # Draw
            return 0

    if is_maximizing:
        max_eval = -math.inf
        
        for r, c in get_empty_cells(board):
            board[r][c] = 'X'
            eval = minimax_alpha_beta(board, depth + 1, False, alpha, beta)
            board[r][c] = ' ' # Backtrack
            
            max_eval = max(max_eval, eval)
            alpha = max(alpha, eval)
            
            if beta <= alpha:
                NODES_PRUNED += 1
                break  # Pruning!
        return max_eval

    else: # Minimizing player ('O')
        min_eval = math.inf
        
        for r, c in get_empty_cells(board):
            board[r][c] = 'O'
            eval = minimax_alpha_beta(board, depth + 1, True, alpha, beta)
            board[r][c] = ' ' # Backtrack
            
            min_eval = min(min_eval, eval)
            beta = min(beta, eval)
            
            if beta <= alpha:
                NODES_PRUNED += 1
                break  # Pruning!
        return min_eval

# ====================================================
# 3. AI Move Selector and Game Manager
# ====================================================

def find_best_move(board):
    """Finds the move that leads to the highest minimax score."""
    best_eval = -math.inf
    best_move = None
    
    # Reset counters for analysis
    global NODES_PRUNED, NODES_VISITED
    NODES_PRUNED = 0
    NODES_VISITED = 0
    
    start_time = time.time()

    for r, c in get_empty_cells(board):
        board[r][c] = 'X'
        # Evaluate the board state after this move, forcing opponent's turn (False)
        eval = minimax_alpha_beta(board, 0, False, -math.inf, math.inf)
        board[r][c] = ' ' # Backtrack

        if eval > best_eval:
            best_eval = eval
            best_move = (r, c)
            
    end_time = time.time()
    
    return best_move, best_eval, end_time - start_time

def run_game():
    """Manages the interactive game flow."""
    board = [[' ' for _ in range(3)] for _ in range(3)]
    
    print("You are 'O' (Minimizing). The AI is 'X' (Maximizing & Unbeatable).")
    
    while not is_terminal(board):
        print_board(board)
        
        # --- HUMAN (O) TURN ---
        if len(get_empty_cells(board)) % 2 != 0: # Check if it's 'O's turn
            while True:
                try:
                    user_input = input("Your turn (O). Enter coordinates (row,col): ")
                    r, c = map(int, user_input.split(','))
                    
                    if 0 <= r < 3 and 0 <= c < 3 and board[r][c] == ' ':
                        board[r][c] = 'O'
                        break
                    else:
                        print("Invalid move. Try again (e.g., 0,0).")
                except ValueError:
                    print("Invalid format. Please use 'row,col' (e.g., 1,2).")
                except EOFError:
                    print("\nGame interrupted. Exiting.")
                    return

        # --- AI (X) TURN ---
        if not is_terminal(board):
            print_board(board)
            print("AI (X) is thinking...")
            
            # Find the optimal move
            move, score, search_time = find_best_move(board)
            r, c = move
            board[r][c] = 'X'
            
            # --- Unique Analysis Output ---
            print_board(board)
            print("--- AI Turn Analysis ---")
            print(f"AI Move: ({r},{c}) | Estimated Board Score: {score}")
            print(f"Nodes Visited: {NODES_VISITED}")
            print(f"Nodes Pruned (Saved by Alpha-Beta): {NODES_PRUNED}")
            if NODES_VISITED > 0:
                print(f"Pruning Efficiency: {NODES_PRUNED / (NODES_VISITED) * 100:.2f}%")
            print(f"Search Time: {search_time:.4f} seconds")
            
            if is_terminal(board):
                break

    # --- Game End ---
    print_board(board)
    if check_win(board, 'X'):
        print("\n🏆 AI (X) wins! (Unbeatable)")
    elif check_win(board, 'O'):
        # This should only happen if the AI made a mistake, which shouldn't occur in Tic-Tac-Toe
        print("\n🎉 You win! (Error in AI logic, or you are a lucky legend!)") 
    else:
        print("\n🤝 It's a Draw! (The intended optimal outcome for the AI against a perfect player)")

# Execute the game
if __name__ == "__main__":
    run_game()
