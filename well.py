import numpy as np
print("sperate number by , ")
a=input().split(',')
a=list(map(int,a))
first_index=a.index(max(a)) if a.count(max(a))>1 and a.index(max(a)) <(len(a)/2) else len(a)-a[::-1].index(max(a))-1

row=max(a)
col=len(a)

well= np.zeros((row, col), dtype=int)

for j in range(col):
    value = a.pop(0)
    for i in range(row):
        if value !=0:
            well[i][j]=1
            value-=1

for i in range(row):
    prev = None                      # column of the last 1 seen
    for j in range(col):
        if well[i, j] == 1:
            if prev is not None:
                well[i, prev+1:j] = 1   # fill between the two 1s
            prev = j

pseudo_size=well.sum(axis=1)-1

max_length=[0]
for i in range(len(pseudo_size)):
    max_length.append((i+1)*pseudo_size[i])

print(max(max_length))