# qno 5
# purchase = int(input("Enter the purchase amount:"))
# if purchase >= 6000:
#     discount = purchase * 0.03
#     print("Discount amount:", discount)
# else:  
#     print("No discount applicable.")
#     if member == "yes":
#         print ("you are a member, you get 30% discount")
# total = purchase - discount
# print("total amount to be paid:", total)


# qno 6
# print("Welcome to the magic forest ")
# direction = input("Which direction do you want to go? (north/south):")
# if direction == "north":
#     print("game over")
# elif direction == "south":
#     print("you entered stage 2 , choice 1:cross the river, choice 2: follow the path")
#     choice = input("Enter your choice (1/2):")
#     if choice == "1":
#         print("you crossed the river end")
#     elif choice == "2":
#         print("you followed the path ")
#         print("you entered stage 3, choice 1: fairy, choice 2: elf")
#         choice2 = input("Enter your choice (1/2):")
#         if choice2 == "1":
#             print(" game over")
#         elif choice2 == "2":
#             print("you win")


# qno 7
# weight = float(input("Enter your weight :"))
# height = float(input("Enter your height :"))
# bmi = weight / (height ** 2)
# print("Your BMI is:", bmi)
# if bmi < 18.5:
#     print("You are underweight.")
# elif 18.5 <= bmi < 25:
#     print("You have a normal weight.")
# elif 25 <= bmi < 30:
#     print("You are overweight.")
# else:
#     print("You are obese.")



# qno 16

# units = int(input("Enter electricity usage in units: "))

# if units < 100:
#     cost = units * 5

# elif units <= 300:
#     cost = (100 * 5) + ((units - 100) * 8)

# else:
#     cost = (100 * 5) + (200 * 8) + ((units - 300) * 10)

# print("Total electricity bill = Rs", cost)




# qno 20
# earth_weight = float(input("Enter your Earth weight: "))
# planet = int(input("Enter a planet number (1-7): "))

# if planet == 1:
#     gravity = 0.38   # Mercury
# elif planet == 2:
#     gravity = 0.91   # Venus
# elif planet == 3:
#     gravity = 0.38   # Mars
# elif planet == 4:
#     gravity = 2.34   # Jupiter
# elif planet == 5:
#     gravity = 1.06   # Saturn
# elif planet == 6:
#     gravity = 0.92   # Uranus
# elif planet == 7:
#     gravity = 1.19   # Neptune
# else:
#     print("Invalid planet number")
#     gravity = None

# if gravity is not None:
#     destination_weight = earth_weight * gravity
#     print("Your weight on the destination planet is:", destination_weight)


# qno 21
# Elevator Control Program

# floor = int(input("Enter target floor (0-10): "))
# weight = float(input("Enter total weight in kg: "))
# door = input("Is the door closed? (yes/no): ")

# # Floor validation
# if floor < 0 or floor > 10:
#     print("INVALID FLOOR")

# # Weight limit check
# elif weight > 500:
#     print("OVERWEIGHT: LIFT CANNOT MOVE")

# # Door status check
# elif door.lower() != "yes":
#     print("WARNING: CLOSE THE DOOR")

# # All conditions satisfied
# else:
#     print("ACTIVATE ELEVATOR MOTION")


# weight = float(input("Enter your weight in kg on Earth: \n"))
# planet = input("Enter the planet number 1-7 you want to calculate weight for: \n")

# planets = {
#     '1': [0.38, 'Mercury'],
#     '2': [0.91, 'Venus'],
#     '3': [0.38, 'Mars'],
#     '4': [2.34, 'Jupiter'],
#     '5': [1.06, 'Saturn'],
#     '6': [0.92, 'Uranus'],
#     '7': [1.19, 'Neptune']
# }

# if planet in planets:
#     weight_on_planet = weight * planets[planet][0]
#     print(f"Your weight on {planets[planet][1]} is: {weight_on_planet:.2f} kg")
# else:
#     print("Invalid planet number. Please enter a number between 1 and 7.")