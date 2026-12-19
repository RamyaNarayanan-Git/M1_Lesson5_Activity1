temp = int(input("Enter today's temperature in Celsius: "))

if temp < 20:
    dress = "jacket"
    print("It is cold today.")
    print("Wear a", dress)
else:
    dress = "t-shirt"
    print("It is warm today.")
    print("Wear a", dress)

is_raining = input("Is it raining today? (yes/no): ")

if is_raining == "yes":
    print("Bring an umbrella!")

wind_speed = int(input("Enter the wind speed in km/h: "))

if wind_speed > 30:
    needs_windbreaker = "yes"
    print("It is windy today.")
    print("Wear a windbreaker over your", dress)
else:
    needs_windbreaker = "no"
    print("It is calm today.")
    print("No windbreaker needed over your", dress)

has_puddles = input("Are there puddles on the ground? (yes/no): ")

if has_puddles == "yes":
    shoes = "boots"
    print("The ground is wet.")
    print("Wear", shoes)
else:
    shoes = "sneakers"
    print("The ground is dry.")
    print("Wear", shoes)

print("")
print("Weather check complete!")

print("===== WEATHER dress PICKER =====")
print("temperature:", temp)
print("dress Chosen:", dress)
print("Raining:", is_raining)
print("Windbreaker Needed:", needs_windbreaker)
print("Shoes Chosen:", shoes)
print("===================================")
