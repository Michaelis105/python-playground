import sys

#class
#__match_args__ 

class MyClass:
    def __init__(self, arg1: int, arg2: str):
        self.arg1 = arg1
        self.arg2 = arg2

    def updateArg1(self, newArg1Value: int):
        self.arg1 = newArg1Value

    def printArgs(self):
        print(self.arg1, self.arg2)

    def __str__(self):
        return str(self.arg1) + self.arg2
    
    def __lt__(self, other):
        pass

    #@staticmethod
    #@classmethod

    __some_private = updateArg1

"""
DOCUMENTATION
"""

def exceptionHandling():
    try:
        x = 1 / 0
    except Exception as e:
        print(f"An error occurred: {e}")
        e.add_note("This is a note about the exception") # add additional information to the exception
        raise(e) # re-raise the exception after handling it
    #except:
        #print("An error occurred")
    finally:
        print("This will always execute")

# ADDS TWO NUMBERS. Useful for passing functions as an argument
def lambdaExamplePower(b):
    return lambda a: a ** b

def practiceKwargs(fruit, **kwargs):
    print(f"Fruit: {fruit}")
    for key, value in kwargs.items():
        print(f"{key}: {value}")

def positionalArgs(a, b, c):
    return a + b + c
#TODO: LEARN


# Default values evaluated at point of function definition in the defining scope.
def defaultArgs(a, x=10, y=20):
    return a + x + y

def controlFlow():
    x = 2
    if x >= 10:
        print("x is greater than or equal to 10")
    elif x >5:
        print("x is greater than 5 but less than 10")
    else:
        print("x is less than 10")

    arr = [20, 30, 40, 50]
    for i in range(len(arr)): # i is the index
        print(arr[i])
        continue

    for i in ["a", "b", "c"]: # i is the element
        print(i)
        break

    collection = {
        "name": "John",
        "age": 30,
        "city": True
    }
    for key, value in collection.copy().items():
        print(f"{key}: {value}")
        del collection[key]
    print(collection)

    for i in range(5):
        continue #do nothing
    else: # else block executes after for loop completes without break
        print("Loop completed without break")
        pass #does nothing but hold space

    x = 0
    match x: # Can also unpack variables
        case 0:
            print("x is zero")
        case 1:
            print("x is one")
        case 2 | 3 | 4:
            print("x is 2, 3, or 4")
        case _:
            print("x is something else")
    
    valid = "blah"
    if valid in {"blah", "bluh", "bluhh"}:
        print("valid")


def assignments():
    a, b = 10, 20
    print(a, b)

def lists():
    myList = [1, 2, 3, 4, 5]
    print(myList)
    print(myList[0]) # 1
    print(myList[-1]) # 5
    print(myList[1:4]) # [2, 3, 4])
    print(myList[::2]) # [1, 3, 5] every other element
    combined = myList + ["a", "b", "c", 3.44] # concatenation
    print(combined)
    myList[0] = 10 # lists are mutable
    print(myList)

    myList.append(6) # add to end of list
    print(myList)

    # LIST ARE PASS BY REFERENCE
    print(id(myList))
    newList = myList[:] # creates a copy of the list
    print(id(newList)) # different memory address
    print(id(myList) == id(newList)) # False

    print(myList)
    myList[1:4] = [20, 30, 40, 9000, 9001] # replace elements at index 1, 2, 3
    print(myList) # [10, 20, 30, 40, 9000, 5, 6]

def strings():
    print(r"HELLO\n" + str(3) + " times") # raw string, no escape characters
    print("""
        Let us see.
          How many lines
          can i print.   
    """)
    dummyString = "Evolution ary2"
    print(dummyString[0:9]) # Evolution
    print(dummyString[5:9]) # tion
    print(dummyString[0:9:2]) # Evolution step 2, every other character
    print(dummyString[0]) # E
    print(dummyString[13]) # 2
    print(dummyString[-2]) # y
    print(dummyString[-4:]) # Evolution ary2
    print(len(dummyString))
    # TODO: STUDY STRING METHODS

def stringsAdv():
    print("NOT YET")

def numbers():
    salary = 201275.41
    salary_per_week = salary / 52
    severance_weeks = 12
    total_severance = salary_per_week * severance_weeks
    print(f"Total severance: {total_severance}")
    print(2 ** 7) # 2 to the power of 7
    # TODO: STUDY NUMBERS METHODS

def main():
    print(sys.argv) # [0] = absolute path to script, [1:] = arguments passed to script
    #l = (lambda a: a + 2)
    #print(l(2))
    #exceptionHandling()
    mine = MyClass(1, "2")
    print(mine)

if __name__ == "__main__":
    #main()
    #mem = []
    #mem.pop

    i = 1011
    g = i
    counter = 0
    while g != 0:
        k = g % 10
        if k == 1:
            counter += 1
        g //= 10
    print(counter)
    