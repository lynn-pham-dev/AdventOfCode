#### PROBLEM ####
#
# P1: Find the IDs with the top three counts
# P2: Find the IDs with the lowest three counts
#
#################

# opening the file!
inputFile = open("input1.txt", "r")

# counter dictionary
counterNum = {}

# reading txt file and separating it into lines (str)
content = inputFile.read()
lines = content.splitlines()

# takes each number in from the txt and adds it to the counter dictionary, if it already exists, it adds 1 to the value
for line in lines:
    if line in counterNum:
        counterNum[line] += 1
    else:
        counterNum[line] = 1

# param 1 is the key, param 2 is the counter
first = (-1, -1)
second = (-1, -1)
third = (-1, -1)


# iterates through the dictionary to find the top three values with the highest count
for num in counterNum:
    count = counterNum[num]

    if count > first[1]:
        third = second
        second = first
        first = (num, count)
    elif count > second[1]:
        third = second
        second = (num, count)
    elif count > third[1]:
        third = (num, count)


# param 1 is the key, param 2 is the counter (large number outside of range)
firstSmall = (-1, 99999)
secondSmall = (-1, 99999)
thirdSmall = (-1, 99999)

# same logic as the loop above, except the logic is reversed to find the lowest three counts
for num in counterNum:
    count = counterNum[num]
    if count < firstSmall[1]:
        thirdSmall = secondSmall
        secondSmall = firstSmall
        firstSmall = (num, count)
    elif count < secondSmall[1]:
        thirdSmall = secondSmall
        secondSmall = (num, count)
    elif count < thirdSmall[1]:
        thirdSmall = (num, count)


# doing the math for the solution
solution = int(first[0]) * int(second[0]) * int(third[0])
solution2 = int(firstSmall[0]) * int(secondSmall[0]) * int(thirdSmall[0])

# printing both solitions
print("Puzzle P1 Solition: ", solution)
print("Puzzle P2 Solution: ", solution2)

# CLOSE THE FILE DUMMY
inputFile.close()