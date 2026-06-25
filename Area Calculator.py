# Area Calculator
print('==================')
print('Area Calculator 📐')
print('==================')

# Get user input for shape
print('Choose a shape to calculate the area:')
print('1) Square')
print('2) Rectangle')
print('3) Triangle')
print('4) Circle')
print('5) Quit')

shape = input('Which shape:  ')

if shape == 'Square':
    side = int(input('Enter the length of a side in cm:  '))
    area = side * side
    print(f' The area is {area}')
elif shape == 'Rectangle':
    length = int(input('Enter the length in cm:  '))
    width = int(input('Enter the width in cm:  '))
    area = length * width
    print(f'The area is {area}') 
elif shape == 'Triangle':
    base = int(int(input('Enter the base in cm:  ')))
    height = int(int(input('Enter the height in cm:  ')))
    area = 1/2 * base * height
    print(f'The area is {area}')
elif shape == 'Circle':
    radius = int(input('Enter the radius in cm:  '))
    area = 3.14 * radius * radius
    print(f'The area is {area}')
else:
    print('Bye!')