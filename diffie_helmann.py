def cle_secrete(p, g, a, b):
    A = pow(g, a, p)
    B = pow(g, b, p)
    k = pow(B, a, p)
    return k

def chiffrement(k, P, m):
    c = []
    for lettre in m:
        if k==1 :
            c.append(pow(k + lettre,1,P))
        else :
            c.append(pow(k * lettre,1,P))
    return c

def dechiffrement(k, P, c):
    d = []
    for lettre in c:
        if k==1 :
            d.append(pow(k - lettre,1,P))
        else :
            k_inv = pow(k,-1,P)
            d.append(pow(lettre*k_inv,1,P))
    return d

# Example :
p = 43
g = 3
a = 4
b = 7

# obtenir la clé secrète k
k = cle_secrete(p, g, a, b)
print("clé secrète k :", k)

# Chiffrement (k, m)
#message = [10,5,37,18,21,9,18]
m = [6,1,18,20,5,12]
c = chiffrement(k ,p , m)
print("message chiffré :", c)

# Dechiffrement (k, c)
message_dechiffre = dechiffrement(k, p, c)
print("message déchiffré:", message_dechiffre)
