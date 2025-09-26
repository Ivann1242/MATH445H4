import numpy as np

np.random.seed(1) 

def estimate_sequence(N, trials=100, eps=0.05, p1=2/3):
    H = -(p1*np.log(p1) + (1-p1)*np.log(1-p1))
    typical = 0
    for t in range(trials):
        x = (np.random.rand(N) < p1).astype(int)
        n1 = int(x.sum())
        n0 = N - n1
        avg_info = -(n1*np.log(p1) + n0*np.log(1-p1)) / N
        if abs(avg_info - H) < eps:
            typical += 1
    return typical / trials, H

for N in [100, 500, 1000]:
    frac, H = estimate_sequence(N)
    print(f"N={N}:  P(A_eps^(N)) = {frac:.3f}   (H={H:.4f})")
