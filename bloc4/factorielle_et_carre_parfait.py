def factorielle(n):
    i=1
    fact=1
    while i <= n:
        fact= i * fact
        i=i+1
    return fact 
print(factorielle(0))

def est_carre_parfait (nombre):
    i=0
    c=0
    while i**2 <= nombre:
        c = i **2

        if c == nombre:
            return True
        i=i+1

    return False
        
print(est_carre_parfait (49))
print(est_carre_parfait (50))