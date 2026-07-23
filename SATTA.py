import random

def print_bord(slot,size,result):
    print("*********")
    x = 0
    while x < size:
       ranNum = random.randint(0,2)
       print(slot[ranNum])
       result.append(slot[ranNum]) 
       x += 1  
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
        print("add balane")
        balance += int(bet)
    else:
        print("remoe balane")
        balance -= int(bet)    
    
    return balance
      
  
def betInput(bet,balance):
   while True: 
    bet = input("amount to bet: ")
    if bet.isdigit() and int(bet) <= balance:
        return bet
        break 
    elif not bet.isdigit():
        print("number only")     
    else:
        print("okat may ray love-day")        
    
result = [] 
balance = 100
slot = [1,2,3]
lenSlot = len(slot)

bet = ' '
bet = betInput(bet,balance)

underLoan = False

while True:
    result=[]
    
    print_bord(slot,lenSlot,result)
    
    won = check_win(result,lenSlot)
    
    if won:
        print("you won")
    else:
        print("you dont won pussy luck")
        
     
        
    balance = balancecheck(balance,bet,won)
    
    print(f"current balance {balance}")
    
    if balance <= 0:
        print("you are bankcrupt(CHUD GAYE GURU !!!)")
        user = input("LOAN ?") 
        if user.lower() == "yes":
            print("muhay hay hay")
            print("+100$ with just 69% of intrest rate")
            balance = 100
            underLoan = True
        elif user.lower() == "no":
            print("FUCK OFF !!!!!!!!!!!!!!")
            break           
   
    
    bet = betInput(bet,balance)




    
