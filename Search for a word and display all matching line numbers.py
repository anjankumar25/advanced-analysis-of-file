d={}
l=1
c=0
a=input("enter")
with open("practice.txt","r") as f:
    for lin in f:
        aa=lin.split()
        if a in aa:
            d[lin]=l
            
            c=c+1
        l=l+1
print(d)
for i in d.values():
    print(f"the word in line_no:{i}")
print(f"total occurence {c}")