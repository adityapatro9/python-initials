counter = 1
prt = ''

for i in range(1,5):
    for j in range(1,i):
        prt = prt + str(counter)
        counter = counter + 1
    print(prt)
    prt = ''
    print()