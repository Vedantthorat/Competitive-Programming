s = 'Vedant Thorat'
stack = []
for ch in s:
    stack.append(ch)
rev = ''
while stack:
    rev+= stack.pop()
print(rev)