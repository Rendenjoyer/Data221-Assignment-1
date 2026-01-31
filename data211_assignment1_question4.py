from random import random

randomValuesList = [random() for i in range(20)]
randomThresholdValue = random()
sortedValuesList = sorted(randomValuesList)
matchingIndicesList = []

for indexPosition, currentValue in enumerate(randomValuesList):
    if currentValue >= randomThresholdValue:
        matchingIndicesList.append(indexPosition)
print("Sorted list:", sortedValuesList)
print("Matching indices:", matchingIndicesList)
if matchingIndicesList:
    print("First matching index:", matchingIndicesList[0])
else:
    print("No matching index")
