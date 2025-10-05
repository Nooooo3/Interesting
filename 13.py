print("Life Calculator")

age = int(input("How old are you? "))
cups = int(input("How many cups of coffee do you drink per day? "))
productivity = float(input("Your productivity (from 0.1 to 1.0): "))
lucky_str = "123"

coffee_lifetime = (cups * 365 * age) 
useless_hours = (age * 365 * 24) * (1 - productivity)

print("Results:")
print("Coffee consumed in lifetime -", coffee_lifetime)
print("Wasted unproductive hours -", useless_hours)

success_score = (cups * int(lucky_str)) + (productivity * 11) - (age / 5)

if success_score > 300:
    print("You're either a genius or overestimating yourself. No more coffee for you!")
elif success_score > 150:
    print("Not bad!")
else:
    print("Maybe have some more coffee?")
