# s = 'A man a plan a canal Panama'
#
# print(s.lower().replace(' ','')==s[::-1].lower().replace(' ',''))
# print(s.lower().replace(' ',''))
# print(s[::-1].lower())


str1 = '\"'
str2 = '\"'
str1 = str1.lower()
str2 = str2.lower()
str1 = str1.replace(' ','')
str2 = str2.replace(' ','')
str1 = str1.replace('"','A')
str2 = str2.replace('"','A')
print(sorted(str1))
print(str2)
if len(str1) != len(str2):
    print('false length')
#print(str1.count(str1[i]))
flag = False
for i in range(0,len(str1)):

    for j in range(0,len(str2)):
        if str1.count(str1[i]) == str2.count(str2[j]):
            flag = True
        else:
            flag = False
        break
print(flag)
print('------------->')


account = '12345678912'
print(account[:4])
print(account[-4:])
a1 = account[:4]
a2 = account[-4:]
a3 = account[4:len(account)-4]

res = ''
for i in range(1,len(a3)+1):
    res += '*'

final = a1+res+a2

print(a3)
print(account)
print(final)