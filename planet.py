earth_weight = float(input("Enter your Earth weight (kg): "))
planet_num = int(input("Enter planet number (1-7): "))

if planet_num == 1:
    weight = earth_weight * 0.38
    planet = "Mercury"
elif planet_num == 2:
    weight = earth_weight * 0.91
    planet = "Venus"
elif planet_num == 3:
    weight = earth_weight * 0.38
    planet = "Mars"
elif planet_num == 4:
    weight = earth_weight * 2.53
    planet = "Jupiter"
elif planet_num == 5:
    weight = earth_weight * 1.07
    planet = "Saturn"
elif planet_num == 6:
    weight = earth_weight * 0.89
    planet = "Uranus"
elif planet_num == 7:
    weight = earth_weight * 1.14
    planet = "Neptune"
else:
    print("Invalid planet number")
    exit()

print(f"Your weight on {planet} is: {weight:.2f} kg")

