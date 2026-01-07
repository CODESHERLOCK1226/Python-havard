name=[]
n = int(input("Number of names you want to write: "))

for _ in range(n):
    name.append(input('What is ur name: '))

file = open("names.txt","a")
for i in name:
    file.write(f"{i}\n")
file.close()