name = input("Halo! What's your name? ")
fav_num = input("Enter your favorite number: ")
fav_num = int(fav_num)  

height = float(input("Enter your height - "))  
happiness = fav_num * height  

print("Hello " + name + ", your happiness level today is: " + str(happiness))
if happiness > 10:  
    print("You look soo happy today!") 

else: 
    print("Don't worry, tomorrow will be better!") 