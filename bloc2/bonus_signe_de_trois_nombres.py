a,b,c= int(input("a: ")),int(input("b: ")),int(input("c: "))
if (a > 0 and b > 0 and c > 0 ) or  (a <0 and b < 0 and c > 0 ) or (a < 0 and b >0 and c < 0) or ( a>0 and b < 0 and c < 0  ) :
    print("positif")
elif (a < 0 and b < 0 and c < 0 ) or  (a <0 and b > 0 and c > 0 ) or (a > 0 and b >0 and c < 0) or ( a>0 and b < 0 and c > 0  ) :
    print("negatif")

else :
    print("nul")
    
