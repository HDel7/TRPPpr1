arr = list()
n = int(input("Anzahl der Elemente eingeben: "))
print("Elemente eingeben: ")
i = 0
while (i < n):
    tmp = int(input(""))
    arr.append(tmp)
    i += 1

print("Array:")
i = 0
while (i < n):
    print(arr[i], end = " ")
    i += 1
print("")