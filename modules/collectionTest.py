from collections import Counter
from collections import defaultdict
from collections import namedtuple

numList = [1, 2, 2, 2, 1, 2, 3, 3, 3, 3, 4, 5, 5, 5, 5, 4, 4, 4]
n = Counter(numList)
print(n)
print(type(n))

miscList = ['ad', 'a', 'b', 1, 1, 2, 2, 3, 3]
m = Counter(miscList)
print(m)
print(type(m))

sentence = 'Today is Tuesday. And I love Tuesday.'
s = Counter(sentence.lower().split(' '))
print(s)

word = 'AdityaPatro'
w = Counter(word.lower())
print(w.most_common())
uni = list(w)
print(uni)

print('--------------------------')

d = {'name': 'Aditya', 'age': 29}
print(d['name'])
# print(d['work'])
d = defaultdict(lambda: 0)
d['name'] = 9
d['work'] = 10
print(d['name'])
print(d)
print(d['work'])
print(d['age'])

print('--------------------------')

num_tuple = (10, 20, 30)
print(num_tuple[0])
Student = namedtuple('Student',['name','rollNo','phone'])
s = Student(name = 'Aditya', rollNo = '76', phone = '9040300382')
print(s.phone)