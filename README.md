This project demonstrates the power of the Minimax Algorithm optimized with Alpha-Beta Pruning in solving the classic game of Tic-Tac-Toe. The AI player ('X') is implemented to be unbeatable, finding the optimal move every time by exhaustively searching the game tree.

The unique feature of this implementation is the real-time analysis provided after every AI move, clearly illustrating the performance benefit of Alpha-Beta Pruning.

🚀 Key Features
Unbeatable AI: Uses the Minimax algorithm to guarantee the best possible outcome (win or draw).

Alpha-Beta Pruning: Implements the optimization technique to drastically reduce the number of nodes searched, improving efficiency.

Interactive Gameplay: Users ('O') input their moves directly in the console (perfect for Google Colab/Jupyter).

Performance Analysis: After every AI turn, the program outputs:

Nodes Visited: Total states explored.

Nodes Pruned: States skipped due to Alpha-Beta optimization.

Pruning Efficiency: The percentage of nodes saved.
