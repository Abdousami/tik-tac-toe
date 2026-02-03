import random

def game():
    try:
        print("TIC TAC TOE GAME\n")
        n=0
        while n not in (1,2):
            n = int(input("enter 1 for player vs player or 2 for player vs computer"))
        if n == 1:
            count = 0
            player_first = True
            print("first player : X")
            print("second player : O")
            table = [[" "," "," "],[" "," "," "],[" "," "," "]]
            while(count < 9):
                x = int(input("enter the ligne (1-3)"))
                y = int(input("enter the column(1-3)"))
                while  x>3 or x<1 or  y>3 or y<1 or table[x-1][y-1] != " " :
                    print("square already used!")
                    x = int(input("enter the ligne (1-3)"))
                    y = int(input("enter the column(1-3)"))
                if player_first :
                    table[x-1][y-1]="X"
                    player_first = False
                else :
                        table[x-1][y-1]="O"
                        player_first = True
                
                for i in range(3):
                    for j in range(3):
                        print(f"|{table[i][j]} ",end=" ")
                    print("|\n")
                winner=""
                for row in table:
                    if row[0] == row[1] == row[2] != " ":
                        winner = row[0]

                for col in range(3):
                    if table[0][col] == table[1][col] == table[2][col] != " ":
                        winner = table[0][col]

                if table[0][0] == table[1][1] == table[2][2] != " ":
                    winner = table[0][0]

                if table[0][2] == table[1][1] == table[2][0] != " ":
                    winner = table[0][2]
                if winner == "X":
                    print("winner is first player (X)")
                    break
                elif winner == "O":
                    print("winner is second player (O)")
                    break
                count+=1
            if winner=="":
                print("Draw")
        else:
            count = 0
            choice = ""
            while choice not in ("y","n"):
                choice = input("you want to choose who goes first ?(y,n)")
            if choice == "y":
                ch =""
                while ch not in ("p","c"):
                    ch = input("player goes first ?(p) , computer goes first (c)")
                if ch == "p":
                    rand = 0
                else :
                    rand =1
            else :
                rand = random.randint(0,1)
            player_first = False
            if rand == 0 :
                print("player first : X , Computer : O")
                player_first = True
            else:
                print("Computer first : X , player : O")
            table = [[" "," "," "],[" "," "," "],[" "," "," "]]
            while(count < 9):
                if(rand == 0):
                    x = int(input("enter the ligne (1-3)"))
                    y = int(input("enter the column(1-3)"))
                    while  x>3 or x<1 or y>3 or y<1 or table[x-1][y-1] != " "  :
                        print("square already used!")
                        x = int(input("enter the ligne (1-3)"))
                        y = int(input("enter the column(1-3)"))
                    if player_first :
                        table[x-1][y-1]="X"
                    else :
                        table[x-1][y-1]="O"
                    rand =1
                else :
                    x = random.randint(0,2)
                    y = random.randint(0,2)
                    while table[x][y] != " " :
                        x = random.randint(0,2)
                        y = random.randint(0,2)
                    if not player_first :
                        table[x][y]="X"
                    else :
                        table[x][y]="O"
                    rand =0
                
                for i in range(3):
                    for j in range(3):
                        print(f"|{table[i][j]} ",end=" ")
                    print("|\n")
                winner=""
                for row in table:
                    if row[0] == row[1] == row[2] != " ":
                        winner = row[0]

                for col in range(3):
                    if table[0][col] == table[1][col] == table[2][col] != " ":
                        winner = table[0][col]

                if table[0][0] == table[1][1] == table[2][2] != " ":
                    winner = table[0][0]

                if table[0][2] == table[1][1] == table[2][0] != " ":
                    winner = table[0][2]
                if winner == "X":
                    if player_first:
                        print("winner is player (X)")
                    else:
                        print("winner is computer (X)")
                    break
                elif winner == "O":
                    if not player_first:
                        print("winner is player (O)")
                    else:
                        print("winner is computer (O)")
                    break
                count+=1
            if winner=="":
                print("Draw")
    except Exception as e :
        print("error in the game :",e)