import random
magic_number = random.randint(1,100)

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
        break
    elif command < magic_number:
        print('Too Low')
    else:
        print('Too High')
