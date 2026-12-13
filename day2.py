#### PROBLEM ####
#
#
# Using the program of the robot (input2.txt),
# find the distance the robot travels through
# a pattern of 'roygbv' lights
#
# # 
#################

# opening the file and storing as a string
robotProgramFile = open("input2.txt", 'r')
robotProgram = robotProgramFile.read()
robotProgram = robotProgram.strip()


# part two START
# proCommand = {}

# for command in robotProgram:
#     if command in proCommand:
#         proCommand[command] += 1
#     else:
#         proCommand[command] = 1

# part two START

r, o, y, g, b, v = [], [], [], [], [], []

for command in robotProgram:
    if command == "r":
        r.append(command)
    elif command == "o":
        o.append(command)
    elif command == "y":
        y.append(command)
    elif command == "g":
        g.append(command)
    elif command == "b":
        b.append(command)
    elif command == "v":
        v.append(command)
        
robotProgram = r + v + b + g + y + o


# algorithm for part 1

# lights
waypoints = "roygbv"

# starting point
index = 0

# total steps
totalSteps = 0

# loops through the program, each character being a "command"
for command in robotProgram:
    counter = 0

    if command == waypoints[index]:
        counter += 6
    else:
        # counter of how many steps from previous position to new position
        while command != waypoints[index]:
            counter += 1
            index = (index + 1) % 6
        
    # adds steps to total number of steps
    totalSteps += counter

# prints the total steps the robot took to complete the program
print("total Steps:     ", totalSteps)
