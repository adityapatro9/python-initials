list1 = [2,3,5,16]
list2 = [5,10,15]

#list1.extend(list2)
# lists = list1 + list2
# lists.sort()
# print(lists)
# if len(lists) % 2 == 0:
#        print('0')
# else:
#         middle_index = len(lists) // 2
#         res = lists[middle_index]
#         print(res)


res = list1 + list2
print(res)
res = res.sort()
print(res)