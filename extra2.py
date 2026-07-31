l = [3,4,0,8,4,1,2,4,9,6]

for i in range(len(l)):
    j = i+1 
    while j < len(l):
        if l[i] == l[j]:
            l.remove(l[j])
        else:
            j += 1

print(l)