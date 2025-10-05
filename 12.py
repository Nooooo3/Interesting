name = input("Halo! What's your name? ")
fav_num = input("Enter your favorite number: ")
fav_num = int(fav_num)  

height = float(input("Enter your height - "))  
happiness = fav_num * height  

print("Hello " + name + ", your happiness level today is: " + str(happiness))
if happiness > 10:  
    print("You look soo happy today!") 
    print("Now it's time to create smth really fantastic!")

else: 
    print("Don't worry, tomorrow will be better!")
    tmrw_happiness = int(input("How much of happiness do you want to have tomorrow? "))
    print(f"Well, you will got {tmrw_happiness * 100} then ;)")
