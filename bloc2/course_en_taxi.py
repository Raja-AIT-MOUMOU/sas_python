prix = float(input("Entrez le prix: "))
h = int(input("Entrez l'heure: "))
if h < 0 or h > 23 or prix < 0 :

    print("erreur ")

if  h < 6 or h >=  20 :
    a_payez= prix*1.5
    print(f"Prix A payez :{a_payez:.2f}DH")
else :

    a_payez= prix
    print(f"Prix A payez : {a_payez:.2f} DH")
    