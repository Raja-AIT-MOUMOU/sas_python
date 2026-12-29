duree_sec = int(input("Entrez la duree du traget en s: "))
duree_h = duree_sec // 3600
duree_rest = duree_sec % 3600
duree_min = duree_rest* 60 // 3600
sec_duree = duree_rest % 60
print(f"{duree_h} h {duree_min} min {sec_duree} s")
