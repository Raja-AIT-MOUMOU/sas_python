c=0
while True :
    n = int(input("Ton nombre : "))
    c=c+1
    if n ==  37:
       print(f"Bravo, trouvé en {c} essais")   
       break
    elif n > 37 :
       print("Trop grand ")
    elif n < 37 :
       print("Trop petit ")

