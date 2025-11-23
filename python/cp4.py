arr = [5,5,3,21,1]
for i in range(len(arr)):
    min_idx = i
    for j in range(i+1,len(arr)):
        if arr[j]< min_idx:
            min_idx = j
    min_idx,arr[i] = arr[i],min_idx
print(arr)