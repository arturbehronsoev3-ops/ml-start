from dis import print_instructions

numbers = [4, 7, 10, 15, 18, 21, 24]
for number in numbers:
    print(number)
print('--------------------------------------------------')
for number in numbers:
    if number % 2 == 0:
        print(number)
print('--------------------------------------------------')
for index, number in enumerate(numbers):
    print(f'{index} - {number}')
print('--------------------------------------------------')


k = 0
for number in numbers:
    if number > 10:
        k = k + 1
print(f'Чисел больше 10: {k}')