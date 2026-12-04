states = ["PATROL", "SCAVENGE", "ATTACK", "RETREAT"]

# Matriks Transisi P[i][j]
transition_matrix = [
    [0.50, 0.30, 0.15, 0.05],  # Dari PATROL
    [0.25, 0.50, 0.15, 0.10],  # Dari SCAVENGE
    [0.10, 0.10, 0.60, 0.20],  # Dari ATTACK
    [0.40, 0.30, 0.05, 0.25]   # Dari RETREAT
]


# Pembangkit angka acak mandiri (0.0 - 1.0) menggunakan Linear Congruential Generator
class CustomRandom:
    def __init__(self, seed=42):
        self.state = seed

    def next_float(self):
        # Konstanta standar LCG (Numerical Recipes)
        self.state = (1664525 * self.state + 1013904223) % (2**32)
        return self.state / (2**32)


def get_next_state(current_idx, rng):
    probs = transition_matrix[current_idx]
    r = rng.next_float()
    cumulative = 0.0
    for idx, p in enumerate(probs):
        cumulative += p
        if r <= cumulative:
            return idx
    return len(probs) - 1


def step_distribution(pi, P):
    n = len(pi)
    next_pi = [0.0] * n
    for j in range(n):
        for i in range(n):
            next_pi[j] += pi[i] * P[i][j]
    return next_pi


# Pengujian Simulasi Stokastik
rng = CustomRandom(seed=42)
curr = 0  # Mulai dari PATROL
print("Simulasi Markov 5 Langkah:")
for step in range(1, 6):
    curr = get_next_state(curr, rng)
    print(f"  Step {step}: {states[curr]}")

# Pengujian Distribusi Probabilitas (pi_0 = [1, 0, 0, 0])
pi = [1.0, 0.0, 0.0, 0.0]
for step in range(1, 4):
    pi = step_distribution(pi, transition_matrix)
    print(f"Distribusi pi_{step}: {[round(x, 4) for x in pi]}")