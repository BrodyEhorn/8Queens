# Programming Project 2: N-Queens Problem
Solving N-Queens problem using hill-climbing search and its variants

## 1. N-Queens Formulation
The N-Queens problem is an example of a constraint satisfaction problem (CSP). The goal is to place N queens on an N*N chessboard so that no two queens threaten each other. 
In this hill climbing implementation, a state is formulated as an array of length N, where the index represents the column and the value at that index represents the row position of the queen in that column. 
For example, for 8 Queens, a state `[3, 0, 4, 7, 1, 3, 0, 2]` denotes a queen at column 0 row 3, a queen at column 1 row 0, and a queen at column 2 row 4. This representation automatically enforces the constraint that no two queens can be in the same column, reducing the search space.

## 2. Program Structure
The program is built using an Object Oriented approach in Python, divided into three main classes:
1. Board: Encapsulates the state of the chessboard, handling neighbor generation, heuristic evaluation, state initialization, and visualization.
2. HillClimbing: Contains static methods representing the algorithms being tested: basic(), sideways(), random_restart_basic(), and random_restart_sideways().
3. Experiment: A test class responsible for running the statistical calculations for the project and printing outputs.

## 3. Heuristic Value Computation
The evaluation heuristic is the number of pairs of queens that are attacking each other. A heuristic of 0 denotes the goal state.

def get_heuristic(self):
    h = 0
    for i in range(self.n):
        for j in range(i + 1, self.n):
            if self.state[i] == self.state[j] or abs(self.state[i] - self.state[j]) == j - i:
                h += 1
    return h

This loops through each distinct pair of columns (i, j) where j > i. It checks two constraints:
* Do they share a row? (self.state[i] == self.state[j])
* Do they share a diagonal? (abs(self.state[i] - self.state[j]) == j - i) If either matches, the conflict count h increments by 1.

## 4. Other Functions/Procedures
* get_neighbors(): Creates a new Board for every possible move of a single queen to a new row within its current column.
* basic(): Executes classical hill climbing. Only strictly moves to neighbors with a lower heuristic score. If trapped at a local minimum, it stops and fails.
* sideways(): Allows up to 100 consecutive "sideways" moves to neighbors with an equal heuristic score to help escape plateau states.
* random_restart_basic() / random_restart_sideways(): Loops the single instances of the above algorithms, resetting random initial Board states every time one fails until a goal state is finally found.

---

## 6. Experimental Results (N = 8)

### Part A: Basic Hill-Climbing Search (No Sideways)
| Runs | Success % | Failure % | Avg Steps (Success) | Avg Steps (Fail) |
| :--- | :--- | :--- | :--- | :--- |
| 50 | 10.00% | 90.00% | 4.40 | 2.91 |
| 100 | 10.00% | 90.00% | 4.40 | 2.97 |
| 200 | 7.50% | 92.50% | 3.80 | 3.09 |
| 500 | 13.20% | 86.80% | 3.91 | 3.14 |
| 1000 | 13.50% | 86.50% | 4.06 | 3.06 |
| 1500 | 12.40% | 87.60% | 4.10 | 3.07 |



### Part B: Hill-Climbing With Sideways Moves
| Runs | Success % | Failure % | Avg Steps (Success) | Avg Steps (Fail) |
| :--- | :--- | :--- | :--- | :--- |
| 50 | 90.00% | 10.00% | 25.40 | 65.00 |
| 100 | 95.00% | 5.00% | 18.34 | 44.80 |
| 200 | 92.50% | 7.50% | 17.84 | 44.00 |
| 500 | 94.80% | 5.20% | 20.28 | 51.62 |
| 1000 | 94.80% | 5.20% | 19.30 | 66.31 |
| 1500 | 93.60% | 6.40% | 19.44 | 61.54 |


### Part C: Random-Restart Hill Climbing
Averaging data over 100 trials.

**Without Sideways Moves:**
* Avg random restarts required: 5.16
* Avg total steps required: 19.91

**With Sideways Moves:**
* Avg random restarts required: 0.07
* Avg total steps required: 25.34