article = input("Article: ")
prix = float(input(" Prix: "))
quantite = int(input("Quantite: "))
remise = float(input("Remise en %: "))
print(f"{quantite} x {article} ")
total = quantite*prix 
remise_finale = (total*remise)/100
a_payer = total - remise_finale 
print(f"Total : {total:.2f} DH")
print(f"Remise : {remise_finale:.2f} DH")
print(f"A payer : {a_payer:.2f} DH")