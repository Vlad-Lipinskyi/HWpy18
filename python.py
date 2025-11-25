print("Завдання 1")


###############
print("")
print("Завдання 2")
numbers = (5, 12, -3, 7, 0, 22, -15)

minimum = numbers[0]
maximum = numbers[0]

for num in numbers:
    if num < minimum:
        minimum = num
    if num > maximum:
        maximum = num

print("Мінімальне значення:", minimum)
print("Максимальне значення:", maximum)


###############
print("")
print("Завдання 3")
def extractSecondElements(nestedTuples):
    resultTuple = []

    for innerTuple in nestedTuples:
        secondElement = innerTuple[1]
        resultTuple.append(secondElement)

    return tuple(resultTuple)


tuplesData = ((1, 2, 3), ('a', 'b', 'c'), (10, 20, 30))
resultTuple = extractSecondElements(tuplesData)
print(resultTuple)


###############
print("")
print("Завдання 4")
text = "Hello, world! Hello, world! Hello, world!"

vowelsSet = "aeiou"
consonantsSet = ("bcdfghjklmnpqrstvwxyz")

vowelsCount = 0
consonantsCount = 0

for char in text:
    if char in vowelsSet:
        vowelsCount += 1
    elif char in consonantsSet:
        consonantsCount += 1

print(f"Кількість голосних: {vowelsCount}, кількість приголосних: {consonantsCount}")


###############
print("")
print("Завдання 5")
def averageValue(numbers):
    total = 0
    count = 0

    for num in numbers:
        total += num
        count += 1

    average = total / count

    return average


nums = (5, 10, 15, 20)
print(averageValue(nums))  


# print("")
# print("Завдання 6")
# def transposeMatrix(matrix):
#     if not matrix:
#         return []

#     rows = len(matrix)
#     cols = len(matrix[0])

#     for row in matrix:
#         if len(row) != cols:
#             return []

#     transposed = []

#     for c in range(cols):
#         newRow = []
#         for r in range(rows):
#             newRow.append(matrix[r][c])
#         transposed.append(tuple(newRow))

#     return transposed

# matrix = [
#     (1, 2, 3),
#     (4, 5, 6),
#     (7, 8, 9)
# ]

# result = transposeMatrix(matrix)
# print("Transposed:", result)


###############
print("")
print("Завдання 7")
def commonElements(tuple1, tuple2):
    return tuple(set(tuple1) & set(tuple2))

a = (1, 2, 3, 4, 5, 11)
b = (3, 5, 7, 9, 11)

print(commonElements(a, b)) 


###############
print("")
print("Завдання 8")
listEight = ("apple", 5, "banana", 2, "cherry", 10, "pineapple")

stringsEight = []
numbersEight = []

for item in listEight:
    if type(item) == str:     
        stringsEight.append(item)
    elif type(item) == int:
        numbersEight.append(item)

print(stringsEight)
print(numbersEight)


###############
print("")
print("Завдання 9")
def smallestElements(*tuplesList):
    result = []
    for currentTuple in tuplesList:
        result.append(min(currentTuple))
    return tuple(result)

print(smallestElements((3, 5, 1), (10, 2), (7, 9, -4)))


###############
print("")
print("Завдання 10")
def getUniqueElements(dataTuple):
    result = []

    for element in dataTuple:
        if dataTuple.count(element) == 1:
            result.append(element)

    return tuple(result)

print(getUniqueElements((1, 2, 2, 3, 4, 4, 5)))


###############
print("")
print("Завдання 11")
def olderThanAverage(people):
    totalAge = 0
    for person in people:
        totalAge += person[1]

    averageAge = totalAge / len(people)

    result = []
    for person in people:
        if person[1] > averageAge:
            result.append(person)

    return tuple(result)

peopleData = (
    ("Іван", 25, "Програміст"),
    ("Марія", 30, "Дизайнер"),
    ("Олег", 40, "Менеджер"),
    ("Анна", 22, "Тестувальник")
)

print(olderThanAverage(peopleData))


###############
print("")
print("Завдання 12")
def getWordsWithLength(text):
    words = text.split()
    result = []

    for word in words:
        result.append((word, len(word)))

    return tuple(result)

print(getWordsWithLength("I like PYTHON"))


###############
print("")
print("Завдання 13")
def averagePrices(products):

    priceSum = {}
    priceCount = {}

    for productId, price in products:
        if productId not in priceSum:
            priceSum[productId] = 0
            priceCount[productId] = 0
        priceSum[productId] += price
        priceCount[productId] += 1

    result = []
    for productId in priceSum:
        avgPrice = priceSum[productId] / priceCount[productId]
        result.append((productId, avgPrice))

    return tuple(result)

productsList = [
    (101, 10.5),
    (102, 20.0),
    (101, 9.5),
    (103, 15.0),
    (102, 22.0)
]

print(averagePrices(productsList))

###############
print("")
print("Завдання 14")
def sortByBirthday(data):
    sortedList = sorted(
        data,
        key=lambda item: (item[1][3:5], item[1][0:2]) 
    )
    return sortedList

people = [
    ("Ivan", "25.12.1999"),
    ("Oksana", "03.04.1995"),
    ("Petro", "14.04.2001"),
    ("Ira", "07.01.1990")
]

print(sortByBirthday(people))


###############
print("")
print("Завдання 15")


###############
print("")
print("Завдання 16")


###############
print("")
print("Завдання 17")
def showTransactionsByType(transactionsList, targetType):
    targetType = targetType.lower()
    result = []

    for transaction in transactionsList:
        transId, amount, transType, date = transaction
        if transType.lower() == targetType:
            result.append(transaction)

    return result


def filterTransactionsByDate(transactionsList, startDate, endDate):
    result = []

    for transaction in transactionsList:
        transId, amount, transType, date = transaction
        if startDate <= date <= endDate:
            result.append(transaction)

    return result

transactions = [
    (101, 250.0, "income", "2025-11-24"),
    (102, -50.0, "expense", "2025-11-23"),
    (103, 500.0, "income", "2025-11-20"),
    (104, -120.0, "expense", "2025-11-25"),
    (105, -15.0, "expense", "2025-11-24"),
]

onlyExpenses = showTransactionsByType(transactions, "expense")
print("Expenses:", onlyExpenses)

filteredByDate = filterTransactionsByDate(transactions, "2025-11-23", "2025-11-25")
print("By date:", filteredByDate)


###############
print("")
print("Завдання 18")