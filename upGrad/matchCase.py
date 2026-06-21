code = int(input('Enter your code:'))

match code:
    case 100:
        print('100% discount')
    case 50:
        print('50% discount')
    case 20:
        print('20% discount')
    case _:
        print('No discount')
