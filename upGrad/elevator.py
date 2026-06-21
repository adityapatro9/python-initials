floor = int(input('Enter your floor number:'))

lift_a = 5
lift_b = 7

dist_a = abs(lift_a - floor)
dist_b = abs(lift_b - floor)

if dist_a < dist_b:
    print('lift A incoming')
else:
    print('lift B incoming')