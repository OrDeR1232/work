weight = float(input("Enter your weight in kg on Earth: \n"))
planet = input("Enter the planet number 1-7 you want to calculate weight for: \n")

planets = {
    '1': [0.38, 'Mercury'],
    '2': [0.91, 'Venus'],
    '3': [0.38, 'Mars'],
    '4': [2.34, 'Jupiter'],
    '5': [1.06, 'Saturn'],
    '6': [0.92, 'Uranus'],
    '7': [1.19, 'Neptune']
}

if planet in planets:
    weight_on_planet = weight * planets[planet][0]
    print(f"Your weight on {planets[planet][1]} is: {weight_on_planet:.2f} kg")
else:
    print("Invalid planet number. Please enter a number between 1 and 7.")
