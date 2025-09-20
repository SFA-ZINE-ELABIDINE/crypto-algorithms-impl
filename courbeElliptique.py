import math
import sympy 

def points_elliptic_curve(a, b, p):
    points = []

    # Vérification du discriminant pour éviter une courbe singulière
    if (4 * a**3 + 27 * b**2) % p == 0:
        print("La courbe est singulière, choisissez d'autres valeurs de a et b.")
        return []

    # Parcourir tous les x dans Fp
    for x in range(p):
        rhs = (x**3 + a*x + b) % p  # membre droit de l'équation
        # Parcourir tous les y dans Fp
        for y in range(p):
            if (y * y) % p == rhs:
                points.append((x, y))
    
    # Ajouter le point à l'infini (optionnel selon le contexte)
    points.append("O")  # Représente le point à l'infini

    return points

# Exemple d'utilisation
a = 1
b = 2
p = 13

points = points_elliptic_curve(a, b, p)
print(f"Points sur E({a},{b}) sur F_{p} :")
for pt in points:
    print(pt)
