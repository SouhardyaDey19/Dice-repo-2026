import random

def roll_dice(num_dice):
    while True:
        rolls =[]
        for i in range(num_dice):
            roll = random.randint(1,7)
            rolls.append(roll)
        return rolls
   
def show_result(rolls):
    
    print('you rolled')
    for i in range(len(rolls)):
        print('Die' +' ' +str(i+1)+': ' + str(rolls[i]))
    

print('Welcome to Dice rolling game....')

play = 'yes'
count = 0
while play == 'yes':
    num_dice = int(input('Enter the number of dice you want to roll: '))
    results = roll_dice(num_dice)
    show_result(results)
    count += 1

    play = input('You want to play again(yes/no):')
   
   
print('Thanks')
print(f'You have rolled {count} times')




     