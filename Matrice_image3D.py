import numpy as np

def matrix_seq(p, n, k):
    size = 2**(k - 1)
    
    # Générer M1
    M1 = np.zeros((size, size), dtype=int)
    for r in range(size):
        for c in range(size):
            power = (r) * size + (c + 1)
            M1[r][c] = pow(p, power, n)
    
    # Puissances de M1 modulo n
    M2 = np.remainder(np.linalg.matrix_power(M1, 2), n)
    M3 = np.remainder(np.linalg.matrix_power(M1, 3), n)
    M4 = np.remainder(np.linalg.matrix_power(M1, 4), n)
    
    # Créer la matrice finale M
    M = np.zeros((2*size, 2*size), dtype=int)
    
    # Remplir les 4 quadrants
    M[:size, :size] = M1
    M[:size, size:] = M2
    M[size:, :size] = M3
    M[size:, size:] = M4
    
    return M

M = matrix_seq(p=2, n=17, k=2)
print(M)
