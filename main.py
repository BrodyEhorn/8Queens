import random

class Board:
    def __init__(self, n=8, state=None):
        self.n = n # Default to an 8x8 board
        
        # State represents the row position of the queen in each column
        # e.g., state[0] = 3 means there is a queen at column 0, row 3
        if state is None:
            self.state = [random.randint(0, self.n - 1) for _ in range(self.n)]
        else:
            self.state = list(state)
            
    def get_heuristic(self):
        # Calculate the total number of attacking pairs of queens
        h = 0
        for i in range(self.n):
            for j in range(i + 1, self.n):
                # Queens attack if they share a row or a diagonal
                if self.state[i] == self.state[j] or abs(self.state[i] - self.state[j]) == j - i:
                    h += 1
        return h

    def get_neighbors(self):
        # Generate all 1-move neighbors by sliding one queen up or down in its column
        neighbors = []
        for col in range(self.n):
            for row in range(self.n):
                if self.state[col] != row:
                    new_state = list(self.state)
                    new_state[col] = row
                    neighbors.append(Board(self.n, new_state))
        return neighbors

    def print_board(self):
        # Print a visual console grid representation of the board state
        for row in range(self.n):
            row_str = ""
            for col in range(self.n):
                if self.state[col] == row:
                    row_str += "Q "
                else:
                    row_str += "- "
            print(row_str)
        print(f"Heuristic: {self.get_heuristic()}")
        
class HillClimbing:
    @staticmethod
    def basic(start_board, max_steps=10000):
        # Basic hill climbing strictly requires a neighbor with a lower heuristic
        current = start_board
        steps = 0
        sequence = [current]
        
        while steps < max_steps:
            current_h = current.get_heuristic()
            if current_h == 0: # If there are no conflicts, we reached the goal state
                return {"success": True, "steps": steps, "sequence": sequence, "final": current}
                
            neighbors = current.get_neighbors()
            
            best_h = float('inf')
            best_neighbors = []
            
            # Identify the best neighbors available from the current state
            for neighbor in neighbors:
                h = neighbor.get_heuristic()
                if h < best_h:
                    best_h = h
                    best_neighbors = [neighbor]
                elif h == best_h:
                    best_neighbors.append(neighbor)
                    
            # Basic Hill Climbing halts if it hits a local minimum or plateau
            if best_h >= current_h:
                return {"success": False, "steps": steps, "sequence": sequence, "final": current}
                
            # Random tie-breaking among best equivalent neighbors
            current = random.choice(best_neighbors)
            sequence.append(current)
            steps += 1
            
        return {"success": False, "steps": steps, "sequence": sequence, "final": current}

    @staticmethod
    def sideways(start_board, max_sideways=100, max_steps=20000):
        # Variant algorithm that allows moving sideways out of plateaus
        current = start_board
        steps = 0
        sideways_count = 0
        sequence = [current]
        
        while steps < max_steps:
            current_h = current.get_heuristic()
            if current_h == 0: # Goal state found
                return {"success": True, "steps": steps, "sequence": sequence, "final": current}
                
            neighbors = current.get_neighbors()
            
            best_h = float('inf')
            best_neighbors = []
            
            # Re-evaluate all potential moving states
            for neighbor in neighbors:
                h = neighbor.get_heuristic()
                if h < best_h:
                    best_h = h
                    best_neighbors = [neighbor]
                elif h == best_h:
                    best_neighbors.append(neighbor)
                    
            if best_h > current_h: # Trapped in a strict trough
                return {"success": False, "steps": steps, "sequence": sequence, "final": current}
                
            if best_h == current_h: # Moving laterally on a flat surface
                sideways_count += 1
                if sideways_count > max_sideways: # Hit limit for sideways wandering
                    return {"success": False, "steps": steps, "sequence": sequence, "final": current}
            else:
                sideways_count = 0 # Moving downhill successfully, reset the plateau count
                
            current = random.choice(best_neighbors)
            sequence.append(current)
            steps += 1
            
        return {"success": False, "steps": steps, "sequence": sequence, "final": current}

    @staticmethod
    def random_restart_basic(n):
        # Keep randomly restarting the basic algorithm until a solution occurs
        restarts = 0
        total_steps = 0
        while True:
            start_board = Board(n)
            result = HillClimbing.basic(start_board)
            total_steps += result["steps"]
            if result["success"]:
                return {"success": True, "restarts": restarts, "total_steps": total_steps, "final": result["final"]}
            restarts += 1

    @staticmethod
    def random_restart_sideways(n):
        # Keep randomly restarting the sideways algorithm until a solution occurs
        restarts = 0
        total_steps = 0
        while True:
            start_board = Board(n)
            result = HillClimbing.sideways(start_board)
            total_steps += result["steps"]
            if result["success"]:
                return {"success": True, "restarts": restarts, "total_steps": total_steps, "final": result["final"]}
            restarts += 1

class Experiment:
    @staticmethod
    def run_part_a(n=8, iterations_list=[50, 100, 200, 500, 1000, 1500]):
        # Test purely basic hill climbing
        print("\n")
        print("          PART A: BASIC HILL-CLIMBING SEARCH          ")
        print(f"{'Runs':<6} | {'Success %':<10} | {'Failure %':<10} | {'Avg Steps (Success)':<20} | {'Avg Steps (Fail)':<20}")
        print("-" * 75)
        
        for num_runs in iterations_list:
            successes, failures = 0, 0
            steps_success, steps_failure = 0, 0
            
            # Consolidate raw run data to form averages
            for _ in range(num_runs):
                board = Board(n)
                result = HillClimbing.basic(board)
                if result["success"]:
                    successes += 1
                    steps_success += result["steps"]
                else:
                    failures += 1
                    steps_failure += result["steps"]
                    
            success_rate = (successes / num_runs) * 100
            failure_rate = (failures / num_runs) * 100
            avg_ss = steps_success / successes if successes > 0 else 0
            avg_sf = steps_failure / failures if failures > 0 else 0
            
            print(f"{num_runs:<6} | {success_rate:>8.2f}% | {failure_rate:>8.2f}% | {avg_ss:>18.2f} | {avg_sf:>18.2f}")

    @staticmethod
    def run_part_b(n=8, iterations_list=[50, 100, 200, 500, 1000, 1500]):
        # Test hill climbing utilizing up to 100 consecutive sideways operations
        print("\n")
        print("       PART B: HILL-CLIMBING WITH SIDEWAYS MOVES      ")
        print(f"{'Runs':<6} | {'Success %':<10} | {'Failure %':<10} | {'Avg Steps (Success)':<20} | {'Avg Steps (Fail)':<20}")
        print("-" * 75)
        
        for num_runs in iterations_list:
            successes, failures = 0, 0
            steps_success, steps_failure = 0, 0
            
            for _ in range(num_runs):
                board = Board(n)
                result = HillClimbing.sideways(board)
                if result["success"]:
                    successes += 1
                    steps_success += result["steps"]
                else:
                    failures += 1
                    steps_failure += result["steps"]
                    
            success_rate = (successes / num_runs) * 100
            failure_rate = (failures / num_runs) * 100
            avg_ss = steps_success / successes if successes > 0 else 0
            avg_sf = steps_failure / failures if failures > 0 else 0
            
            print(f"{num_runs:<6} | {success_rate:>8.2f}% | {failure_rate:>8.2f}% | {avg_ss:>18.2f} | {avg_sf:>18.2f}")

    @staticmethod
    def print_sequences(algorithm_func, name, n=8, num_sequences=4):
        # Output the logical steps and exact grid history of algorithm behaviors
        print(f"\nPrinting 4 Search Sequences for {name}:")
        for i in range(num_sequences):
            print(f"\n>>> Sequence {i + 1} <<<")
            board = Board(n)
            print("Initial State (Step 0):")
            board.print_board()
            
            result = algorithm_func(board)
            seq = result["sequence"]
            
            if len(seq) > 1:
                # If sequence is extremely long (found frequently in sideways moves), abbreviate it
                if len(seq) > 15:
                    print(f"\n... (skipping intermediate steps, total steps taken: {result['steps']}) ...")
                    print(f"\nStep {result['steps'] - 1} State:")
                    seq[-2].print_board()
                else:
                    for step, state in enumerate(seq[1:-1], 1):
                        print(f"\nStep {step} State:")
                        state.print_board()
                        
                print(f"\nFinal State (Step {result['steps']}) - {'SUCCESS' if result['success'] else 'FAILURE'}:")
                seq[-1].print_board()
            else:
                print(f"Algorithm finished immediately (Randomly started at goal! or failed immediately)")

    @staticmethod
    def run_part_c(n=8, num_trials=100):
        # Quantify execution resources required to natively find goal configurations
        print("\n")
        print("          PART C: RANDOM-RESTART HILL-CLIMBING        ")
        print(f"Averaging data over {num_trials} trials...\n")
        
        # Determine stats for purely basic random resets
        total_restarts_basic = 0
        total_steps_basic = 0
        for _ in range(num_trials):
            result = HillClimbing.random_restart_basic(n)
            total_restarts_basic += result["restarts"]
            total_steps_basic += result["total_steps"]
            
        print("Without Sideways Moves:")
        print(f"  > Avg random restarts required : {total_restarts_basic / num_trials:.2f}")
        print(f"  > Avg total steps required     : {total_steps_basic / num_trials:.2f}\n")
        
        # Determine stats for sideways-allowed random resets
        total_restarts_sideways = 0
        total_steps_sideways = 0
        for _ in range(num_trials):
            result = HillClimbing.random_restart_sideways(n)
            total_restarts_sideways += result["restarts"]
            total_steps_sideways += result["total_steps"]
            
        print("With Sideways Moves:")
        print(f"  > Avg random restarts required : {total_restarts_sideways / num_trials:.2f}")
        print(f"  > Avg total steps required     : {total_steps_sideways / num_trials:.2f}")

def main():
    while True:
        try:
            n_input = input("\nEnter the number of Queens (N) [Press Enter for default: 8]: ")
            n = 8 if n_input.strip() == "" else int(n_input)
            if n < 4:
                print("N must be at least 4. Please try again.")
                continue
        except ValueError:
            print("Invalid input. Please enter an integer.")
            continue
            
        print("\n=== N-Queens Hill-Climbing Assignment ===")
        print("Running Comprehensive Assignment Report (Parts A, B, and C)...\n")
        
        # Execute the testing sequences natively 
        Experiment.run_part_a(n)
        Experiment.print_sequences(HillClimbing.basic, "Basic Hill Climbing", n)
        Experiment.run_part_b(n)
        Experiment.print_sequences(HillClimbing.sideways, "Sideways Hill Climbing", n)
        Experiment.run_part_c(n)
        
        break

if __name__ == "__main__":
    main()
