# find minimum element in stack

stack = [4,44,22,44,33,22]

min_ele = stack[0]
for i in stack:
    if i < min_ele:
        min_ele = i
print(min_ele)