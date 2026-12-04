f=open('./notes.txt',"r")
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
    myDict[l[0]]=[l[1],l[2:]]
print(myDict)

#question4 
for k,v in myDict.items():
    print("la moyenne de ",v[0]," est : ",end="")
    s=0
    for n in v[1]:
        s=s+int(n)
    moy=round(s/3,2)
    print(moy)
