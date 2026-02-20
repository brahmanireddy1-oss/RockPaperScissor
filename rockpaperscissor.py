import random
choices=["rock","scissor","paper"]
def balance():
    while True:
        balance=input("enter amount in your balance")
        if balance.isdigit():
            b1=int(balance)
            if b1>0:
                break
            else:
                print("enter valid amount :")
    return balance
def bet():
    while True:
        bet=input("enter  bet amount :")
        if bet.isdigit():
            b2=int(bet)
            if b2>0:
                break
            else:
                print("enter valid  bet amount")
    return b2
def beton():
    while True:
        b3=input("enter your bet from the choices given").lower()
        if b3 in choices:
            break
        else:
            print("select valid bet option")
def choosechoice():
    cc=random.choice(choices)
    return cc

bala=int(balance())
while bala!=0:
    print("choose from these options to bet on \n ROCK \n PAPER \n SCISSOR")
    userchoice=beton()
    betamount=bet()
    compchoice=choosechoice()
    print("computer choose-",compchoice)

    if userchoice==compchoice:
            print("game is drawn")
    elif(
            (userchoice=="rock" and compchoice=="scissor")or
            (userchoice=="scissor" and compchoice=="paper")or
            (userchoice=="paper" and compchoice=="rock")):
            print("you won the match")
            bala=bala+betamount 
            print(f"your betamount {betamount} is credited to your balance")
            print(f"your curent balance is{bala}")   
    else:
            print("u loose")
            bala=bala-betamount
            print(f"your betamount {betamount} is debited from your balance")
            print(f"your curent balance is{bala}")  

    if bala==0:
         print("game over u have no money left")
         break
    again=input("do u want to play again(yes/no)").lower()
    print("\n \n \n")
    if again!="yes":
         print("byee")
         break
         


        

