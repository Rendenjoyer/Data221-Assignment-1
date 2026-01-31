def distributionAnalysis(numbersList):
    totalNumbers = len(numbersList)
    percentageByValue = {}
    uniqueSortedValues = sorted(set(numbersList))
    for current_value in uniqueSortedValues:
        countLessThanEqual = sum(1 for number in numbersList if number <= current_value)
        percentage = countLessThanEqual/totalNumbers
        percentageByValue[current_value] = percentage

    return percentageByValue
print(distributionAnalysis([3, 1, 2, 3, 4, 2]))