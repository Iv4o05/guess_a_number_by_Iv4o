import random
magic_number = random.randint(1,100)
username = input('Please type your Username: ')

print()
print(f"Hello, {username}!")
print("Welcome to 'Guess A Number!'")
print("Your mission is to guess as much as possible numbers!")
print("Are you ready?")
print("Let's Start!")
print()

while True:
    command = input("Guess the number (1,100): ")
    if not command.isdigit():
        print('Invalid input!')
        print('Please try again...')
        continue
    command = int(command)
    if command == magic_number:
        print('Yes, you guessed the number!')
        print('Congratulations!')
        print()
        break
    elif command < magic_number:
        print('Too Low')
    else:
        print('Too High')

print('Do you want to play again?')
command = input('Yes or No: ')

if command == 'Yes' or command == 'yes':
    magic_number = random.randint(1, 100)
    while True:
        command = input("Guess the number (1,100): ")
        if not command.isdigit():
            print('Invalid input!')
            print('Please try again...')
            continue
        command = int(command)
        if command == magic_number:
            print('Yes, you guessed the number!')
            print('Congratulations!')
            print()
            break
        elif command < magic_number:
            print('Too Low')
        else:
            print('Too High')
elif command == 'No' or command == 'no':
    print(f'Thank you for the game {username}!')
    print('Goodbye!')
    exit()

print('Do you want to play again?')
command = input('Yes or No: ')

if command == 'Yes' or command == 'yes':
    print('Congratulations, you are so good!')
    print('Do you want to make it harder?')
    command = input('Yes or No: ')
    print()
    if command == 'Yes' or command == 'yes':
        print('Great, now you are on 2nd level!')
        magic_number = random.randint(1, 200)
        while True:
            command = input("Guess the number (1,200): ")
            if not command.isdigit():
                print('Invalid input!')
                print('Please try again...')
                continue
            command = int(command)
            if command == magic_number:
                print('Yes, you guessed the number!')
                print('Congratulations!')
                print()
                break
            elif command < magic_number:
                print('Too Low')
            else:
                print('Too High')
    elif command == 'No' or command == 'no':
        magic_number = random.randint(1, 100)
        while True:
            command = input("Guess the number (1,100): ")
            if not command.isdigit():
                print('Invalid input!')
                print('Please try again...')
                continue
            command = int(command)
            if command == magic_number:
                print('Yes, you guessed the number!')
                print('Congratulations!')
                print()
                break
            elif command < magic_number:
                print('Too Low')
            else:
                print('Too High')
elif command == 'No' or command == 'no':
    print(f'Thank you for the game {username}!')
    print('Goodbye!')
    exit()

print('Do you want to play again?')
command = input('Yes or No: ')

if command == 'Yes' or command == 'yes':
    print('Congratulations, you are so good!')
    print('Do you want to make it harder?')
    command = input('Yes or No: ')
    if command == 'Yes' or command == 'yes':
        print('Great, now you are on leval 3!')
        print('Now you will have only 5 times to try to guess the number!')
        print("Let's start!")
        print()
        magic_number = random.randint(1, 100)
        is_guessed = False
        for number_of_try in range(1, 6):
            command = input("Guess the number (1,100): ")
            if not command.isdigit():
                print('Invalid input!')
                print('Please try again...')
                continue
            command = int(command)
            if command == magic_number:
                print('Yes, you guessed the number!')
                print('Congratulations!')
                print(f'You guessed the number for {number_of_try} try')
                print()
                is_guessed = True
                break
            elif command < magic_number:
                print('Too Low')
            else:
                print('Too High')
            print(f'You have only {5 - number_of_try} try more!')
        if not is_guessed:
            print("Sorry, you didn't guess the number")
    elif command == 'No' or command == 'no':
        magic_number = random.randint(1, 100)
        while True:
            command = input("Guess the number (1,100): ")
            if not command.isdigit():
                print('Invalid input!')
                print('Please try again...')
                continue
            command = int(command)
            if command == magic_number:
                print('Yes, you guessed the number!')
                print('Congratulations!')
                print()
                break
            elif command < magic_number:
                print('Too Low')
            else:
                print('Too High')
elif command == 'No' or command == 'no':
    print(f'Thank you for the game {username}!')
    print('Goodbye')
    exit()

print('Thank you for the game!')
print('Goodbye')
