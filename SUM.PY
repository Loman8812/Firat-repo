print('welcome, wanna play a game? ')

answer = input('yes/no: ')
if answer == 'no':
    print('aww, ok, maybe next time! ')
    exit()
elif answer == 'yes':
    print('great! let\'s play a game where you give me numbers and i give you the sum! with a twist ')
else:
    print('please answer yes or no next time!')
    exit()
# ...existing code...

number1 = (input('enter a number: '))
number2 = (input('enter another number: '))
sum = int(number1) + int(number2)   
print('the sum is:', sum)

if sum < 15:
    number3 = (input('give me one more number: '))
    sum = int(sum) + int(number3)
    print('the new sum is:', sum)

if sum < 15:
    print('aww, sum is less than 15, thank you for your time! ')
    exit()

# it is over goodbye

