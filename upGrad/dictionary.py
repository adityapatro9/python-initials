str = 'Aditya'
alpha = {}
for ch in str.lower():
    alpha[ch] = alpha.get(ch,0)+1

print(alpha)

alpha.pop('y')

print(alpha)