fichier=open("Table_de_multiplication.txt","w+")
for i in range(1,11):
    fichier.write(f"la  table de multiplication de {i}:\n")
    for j in range(1,11):
        fichier.write(f"0{i}*{j}={i*j}\n")
    fichier.write("\n")
fichier.close()

