print('Formula: Velocity = Acceleration * Time + Initial Velocity ...(V = at + u)')
print('Formula: Momentum = Mass * Velocity ...(P = mv)') 
print('Formula: Force = Mass * Acceleration ...(F = ma)')
print('Formula: Velocity =Displacement / Time ...(V = s/t)')
print('Formula: Weight = Mass * Acceleration due to gravity ...(W = mg)')
selected_formula = input('\nWhat formula would you like to use?\nEnter a formula between a-e: ')
if selected_formula == 'a':
    acceleration = float(input('Enter acceleration:')) 
    time = float(input('Enter time:'))
    initial_vel = float(input('Enter initial velocity:')) 
    velocity = acceleration * time + initial_vel 
    print('Velocity =' + str(velocity) +'m/s') 
elif selected_formula == 'b':
    mass = float(input('Enter mass:'))
    velocity = float(input('Enter velocity:')) 
    momentum = mass * velocity
    print('Momentum =' + str(momentum) + 'kg*m/s') 
elif selected_formula == 'c':
    mass = float(input('Enter mass:'))
    acceleration = float(input('Enter acceleration:')) 
    force = mass * acceleration
    print('Force =' + str(force) + 'N')
elif selected_formula == 'd':
    displacement = float(input('Enter displacement:')) 
    time = float(input('Enter time:'))
    velocity = displacement/ time
    print('Velocity =' + str(velocity) + 'm/s')
elif selected_formula == 'e':
    mass = float(input('Enter mass:'))
    gravity = 9.8 # Acceleration due to gravity
    weight = mass * gravity
    print('Weight =' + str(weight) + 'N')
else:
    print('Invalid formula. \nPlease enter a formula between a and e') 