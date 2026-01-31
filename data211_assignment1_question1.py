threshold = 100
product = 1
currentNumber = 1

while currentNumber <= threshold:
    currentNumber = currentNumber * product
    product += 1
print(currentNumber)