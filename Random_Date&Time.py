import random
import time

St = input("Enter the start date in the format MM/DD/YYYY: ")
En = input("Enter the end date in the format MM/DD/YYYY: ")

def getRandomDate(start, end):
    print("printing random date between", start, "and", end)
    randomGenerator = random.random()
    dateFormat = "%m/%d/%Y"

    startTime = time.mktime(time.strptime(start, dateFormat))
    endTime = time.mktime(time.strptime(end, dateFormat))

    randomTime = startTime + randomGenerator * (endTime - startTime)
    randomDate = time.strftime(dateFormat, time.localtime(randomTime))
    return randomDate

print("A random date between", St, "and", En, "is", getRandomDate(St, En))