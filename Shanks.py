import random
import math

def echange_de_clef(g, p):
    # Choix des secrets
    a = random.randint(1, p - 2)
    b = random.randint(1, p - 2)

    # Calcul des clés publiques
    A = pow(g, a, p)
    B = pow(g, b, p)

    # Clé partagée
    cle_A = pow(B, a, p)
    cle_B = pow(A, b, p)

    assert cle_A == cle_B  # Doit être égale
    return a, b, A, B, cle_A

# Exemple
print("Échange de clef :")
a, b, A, B, cle = echange_de_clef(102, 1259)
print(f"a={a}, b={b}, A={A}, B={B}, clé partagée={cle}")

def shanks(g, h, p):
    m = math.isqrt(p - 1) + 1

    # Baby steps
    baby_steps = {pow(g, i, p): i for i in range(m)}

    # Pré-calcul
    g_inv = pow(g, -m, p)  # g^(-m) mod p

    # Giant steps
    for j in range(m):
        value = (h * pow(g_inv, j, p)) % p
        if value in baby_steps:
            return j * m + baby_steps[value]
    return None  # Pas trouvé

def est_generateu_g(g, p):
    facteurs = set()
    phi = p - 1

    # Trouver les facteurs premiers de p-1
    n = phi
    i = 2
    while i * i <= n:
        if n % i == 0:
            facteurs.add(i)
            while n % i == 0:
                n //= i
        i += 1
    if n > 1:
        facteurs.add(n)

    # Vérification de la condition pour chaque facteur
    for q in facteurs:
        if pow(g, phi // q, p) == 1:
            return False
    return True

print("Vérification que g = 102 est un générateur de F*_1259 :", est_generateu_g(102, 1259))

x = shanks(102, 1000, 1259)
print(f"Solution de 102^x ≡ 1000 mod 1259 : x = {x}")