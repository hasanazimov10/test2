a = input()
cut = 0
tek = 0
for i in a:
    n = int(i)
    if n == 0:
        break
    elif n %2 == 0:
        cut += 1
    else:
        tek += 1
print(cut*tek)