hourly_rate = 100
hours_parked = 0

wallet = int(input('Enter the initial balance:'))

while wallet < hourly_rate:
    print('Wallet Balance low! Please recharge to proceed')
    print('Would you like to recharge?')
    choice =  input('Yes/No')
    if choice == 'yes':
        print('How much would you like to recharge?')
        recharge_amount = int(input('Enter the amount to recharge:'))
        wallet += recharge_amount
    else:
        print('Thank you! Please visit again!')
        break

if wallet > hourly_rate:
    print('Welcome to the Parking!')