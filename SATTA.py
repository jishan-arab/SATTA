
# want to make 2 var system for loan one which will be used amount(-ve)
# and other to be paid amount (+ve about with intres )


import random

def print_bord(slot,size,result):
    print("*********")
    x = 0
    while x < size:
       ranNum = random.randint(0,2)
       print(slot[ranNum],end=" ")
       if x != size -1:
           print("|",end=' ')
       result.append(slot[ranNum]) 
       x += 1  
    print()   
    print("*********")    
    
 
    
def check_win(result,size):
  temp = result[size-1]
  x=0
  while x < size - 1:
      if temp != result[x]:
        return False  
      x = x + 1
  return True
  
def balancecheck(balance,bet,won):
    if won:   
        balance += int(bet)
    else:   
        balance -= int(bet)    
    
    return balance
      
  
def betInput(bet,balance):
   while True: 
    bet = input("amount to bet: ") 
    if bet == '0':
        print("CHUT YEA SAM JA ??")         
    elif (bet.isdigit() and (int(bet) <=balance)): 
        return bet
        break 
    elif not bet.isdigit():
        print("number only")
    else:
        print("okat may ray love-day")  
        print(f"!!bet below {balance}")      
    
result = [] 
balance = 100
slot = [1,2,3]
lenSlot = len(slot)

underLoan = False
loanAmount = 0

bet = ' '
bet = betInput(bet,balance)



while True:
    result=[]
    
    print_bord(slot,lenSlot,result)
    
    won = check_win(result,lenSlot)
    
    if won:
        print("you won")
    else:
        print("you dont won pussy luck")
        
    # add intrest every round
    if underLoan:
      pass 
  
       
    balance = balancecheck(balance,bet,won)
    print(f"{{current balance {balance}}}")
     
    # not unser loan 
    if balance <= 0 and not(underLoan):
        print("you are bankcrupt(CHUD GAYE GURU !!!)")
        user = input("LOAN ?")
        if user.lower() == "yes":
            print("\033c", end="")
            print("muhay hay hay")
            print("+100$ with just 69% of bet intrest rate every turn")
            loanAmount = 100
            balance = 100
            print(f"{{current LOAN {loanAmount}$}}")
            print(f"{{current balance : {balance}$}}")
            underLoan = True
        else:
            print("FUCK OFF !!!!!!!!!!!!!!")
            break           
   
    bet = betInput(bet,balance)
    if bet:
        print("\033c", end="")