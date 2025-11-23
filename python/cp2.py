s = 'Vedant ThORAT'
dict = {}
for ch in s:
    if ch in dict:
        dict[ch]+=1
    else:
        dict[ch]=1
print(dict)