file=open("Codingal.txt","r")
print(file.readline())
file.seek(0)
print(file.read(12))
print(file.readlines())
file.seek(0)
for i in file:
    print(i)
file.close()