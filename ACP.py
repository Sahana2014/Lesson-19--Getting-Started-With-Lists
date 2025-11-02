#Create a list of square values of numbers between specified ranges by the user, and then separate the odd and even values.

#There's some problem in the visual studio mam, I'm getting error while running this code, like I'm not able to see the output. So, I don't know whether it's correct or not.

start = int(input("Enter the start of the range: "))
end = int(input("Enter the end of the range: "))
squares = [x**2 for x in range(start, end + 1)] 
#I'm not sure about this line: (the line above (just a guess (for the format)))
print("List of square values:", squares)

even_squares = [x for x in squares if x % 2 == 0]
print("Even square values:", even_squares)

odd_squares = [x for x in squares if x % 2 != 0]
print("Odd square values:", odd_squares)