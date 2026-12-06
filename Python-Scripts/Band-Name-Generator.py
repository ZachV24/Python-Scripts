#Create a greeting for your program.
#Ask the user for the city that they grew up in and store it in a variable.
#Ask the user for the name of a pet and store it in a variable.
#Combine the name of their city and pet and show them their band name.

print("Welcome to the Band Name Generator.")

#Takes the input for the name of the city and send it on a different line with \n
city_name = input("What's the name of the city you grew up in?\n")

#Takes the input for the name of the pet name and send it on a different line with \n
pet_name = input("What is your pet's name?\n")

#Prints the band name
print("Your band name could be: " + city_name + " " + pet_name)