volume = float(input("Volume en m3: "))

if volume < 0:
   print("erreur")
elif volume <=6 :
   tranche1 = volume*2
   
elif  volume <=20:
   tranche1 =6*2
   tranche2 = (volume -6)*5
   a_payez = tranche1 + tranche2
else  :
   tranche1 = 6*2
   tranche2 = 14*5
   tranche3 = (volume - 20) * 8
   a_payez = tranche1 + tranche2 + tranche3

if volume >=0:

   print(f"À payer : {a_payez} DH")

