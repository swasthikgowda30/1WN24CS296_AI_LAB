import math
import random

N = 8

def cost(state):

    c = 0
    for i in range(N):
        for j in range(i + 1, N):
            if state[i] == state[j] or abs(state[i] - state[j]) == j - i:
                c += 1
    return c

def random_neighbour(state):
    nxt = state[:]
    col = random.randrange(N)
    nxt[col] = random.choice([r for r in range(N) if r != state[col]])
    return nxt

def simulated_annealing(T=100.0, alpha=0.995, T_min=1e-3):
    current = [random.randrange(N) for _ in range(N)]      
    while T > T_min:                                       
        if cost(current) == 0:                             
            break
        nxt = random_neighbour(current)
        dE = cost(current) - cost(nxt)
        if dE > 0:
            current = nxt
        elif random.random() < math.exp(dE / T):           
            current = nxt
        T *= alpha                                        
    return current

def print_board(state):
    for r in range(N):
        print(" ".join("Q" if state[c] == r else "." for c in range(N)))

if __name__ == "__main__":
    # Restart if a run gets stuck in a local minimum
    attempt = 0
    while True:
        attempt += 1
        solution = simulated_annealing()
        if cost(solution) == 0:
            break
    print(f"Solved on attempt {attempt}")
    print("State (row of queen in each column):", solution)
    print("Cost:", cost(solution))
    print_board(solution)