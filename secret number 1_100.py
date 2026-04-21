import random
def play():
    secret_number = random.randint(1, 100)
    while True:
        essai = int(input("Guess the number (1-100) : "))
        if essai < secret_number:
            print("Too small !")
        elif essai > secret_number:
            print("Too big !")
        else:
            print("Well played !")
            break
    
while True:
    play()
    answer = input("Want to replay ? : yes ? or no ? ")
    if answer == "yes":
               continue
    else:
               print("goodbye !")
               break
               


    


