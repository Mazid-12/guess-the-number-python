import random


number = random.randint(1, 100)



score = 100

tries = 0



while True:
    raw_choice = input("Enter a number (1-100): ")

    try:
       choice = int(raw_choice)
       
       
       if choice > 100 or choice < 1:
           score -=10
           tries +=1

           print(f"Out of range! score = {score}")
           
       elif choice < number:
            score -=10
            tries +=1
            print(f"too low! score = {score}")
        
       elif choice > number:
            score -=10
            essaie +=1
            print (f"too high! score = {score}")

       else:
           essaie += 1
           print (f"Correct! You found the number {number} in {essaie} tries. You score is {score}")
           break


    except ValueError:
        print("Incorrect!")