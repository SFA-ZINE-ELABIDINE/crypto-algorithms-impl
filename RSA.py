import sympy as sp
import random


random_int = random.randint(1, 100)
i = 2 * 3**5

p = sp.nextprime(i)
q = sp.nextprime(2*i)
e = sp.nextprime(random_int)
#message
m = 546  



print(f"p : { p}")
print(f"q : { q}")

print("-----------------------")

n = p * q
print(f" n : {n}")

print("-----------------------")

Phi = (p - 1 ) * (q - 1)
print(f"Phi : {Phi}")

print("-----------------------")




print(f"e = {e}")

print("-----------------------")

d = pow(e ,-1,Phi)
print(f"d = {d}")

print("-----------------------")


clePub = (n,e)
print(f"cle public : {clePub} ")

print("-----------------------")


clePrv = (Phi,d)
print(f"cle prive : {clePrv}")

print("-----------------------")


print(f"message : {m}")

print("-----------------------")

c = pow(m,e,n)
print(f" message Crypté : {c}")

print("-----------------------")

dechiffre = pow(c,d,n)
print(f" message Decrypté : {dechiffre}")