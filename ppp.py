import math as mt


a=min(10,5,20)
print(a)
b=max(10,5,20)
print(b)
c=abs(-7.25)
print(c)
d=pow(4,3)
print(d)
e=round(3.75)
print(e)
y=int(mt.sqrt(64))
print(y)
g=mt.ceil(4.2)
print(g)
h=mt.floor(4.7)
print(h)
k=int(mt.pi)
print(k)
l=mt.log10(1000)
print(l)

#ile handling
tx = open("firstphython.txt", "a")
tx.write("""This is my first file handling in python.
         dhjewfkjwegtrwuegjvahsfkfrjhruhhurur chctry urrtruyfaree
         tfnfjrjrruuururhhhhjjjjjjjjjjhrqh""")

tx.close()
tx = open("firstphython.txt", "r")
print(tx.read())
tx.close()