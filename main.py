f=open('./files/notes.txt',"r")
#res=f.read()#lire le contenu du fichier sous forme d'une chaine str
#res2=f.readline()#lire uniquement la premiére ligne
#res3=f.readlines()#lire toutes les lignes sous forme d'une liste

#Question1 
res=f.readlines()
print(res)
for e in res:
    print(e.strip())

#Question2
newList=[]
for e in res:
    l=e.strip().split(';')
  
    t=(l[0],l[1])
    newList.append(t)
print(newList)
#Question3
myDict=dict()
for e in res:
    l=e.strip().split(';')
    myDict[l[0]]=l[1:]
print("*****************myDict***********************")
print(myDict)


#question4 && Question5

moyMax=-1
majorant=""
for k,v in myDict.items():
    print("la moyenne de ",v[0]," est : ",end="")
    s=0
    for n in v[1:]:
        s=s+int(n)
    moy=round(s/3,2)
    print(moy)
    if moy>=moyMax:
        moyMax=moy
        majorant=v[0]
print("*"*100)
print(f"le majorant est : {majorant},sa moyenne est : {moyMax}")
#question 6

for k,v in myDict.items():
    s=0
    for n in v[1:]:
        s=s+int(n)
    moy=round(s/3,2)
    if moy>15:
        print(f"{v[0]} a une moyenne supérieure à 15 qui vaut : {moy}")

#question 7
admis=[]
for k,v in myDict.items():
    s=0
    for n in v[1:]:
        s=s+int(n)
    moy=round(s/3,2)
    s=[k]
    if moy>10:
        s.extend(v)#append items of list v one by one
        l=";".join(s)+"\n"
        admis.append(l)

print("*"*500)
print(admis)
#enregistrer les lignes de la liste admis dans un fichier text : admis.txt
#* etape 1 : chaque element de la liste admis doit être de type string (déja réalisé)
#* etape 2 : ouvrir un fichier en mode ecriture et y ecrire les elements de la liste ligne par ligne 
f=open("./files/admis.txt","w")
#f.writelines(admis)
for e in admis:
    f.write(e)
f.close()
        