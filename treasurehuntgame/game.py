import random

grid=[

]
def placeoft():
    for i in range(5):
        row=[]
        for g in range(5):
            row.append('-')

        grid.append(row)

def randomt():
    row=random.randint(0,4)
    collem=random.randint(0,4)
    return row,collem

def game():
    placeoft()
    row,collem=randomt()
    while True:

        print(f'current grid place: ')
        for i in grid:
            print(' '.join(i))
            
        userrow=int(input('enter the row number(0-4)'))
        usercollem=int(input('enter the collem number(0-4)'))
        
        if row==userrow and collem==usercollem:
            print('youre right')
            break

        else:
            print('you are not correct')
    

game()