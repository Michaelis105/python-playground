import sys
from typing import OrderedDict

"""
Multiline comment
"""
class CheatSheet:
    
    # Comment
    def __init__(self, i: int, s: str, l: list[float]): 
        self.i = i
        self.s = s
        self.l = l

    def __str__(self):
        ", ".join([212, 21])
        return str(self.arg1) + self.arg2
    
    def __lt__(self, other):
        pass

    @staticmethod
    def strings():
        print(r"HELLO\n" + str(3) + " times") # raw string, no escape characters
        print(f"Formatted string {a}")
        dummyString = "Evolution ary2"
        print(dummyString[0:9]) # Evolution
        print(dummyString[5:9]) # tion
        print(dummyString[0:9:2]) # Evolution step 2, every other character
        print(dummyString[0]) # E
        print(dummyString[13]) # 2
        print(dummyString[-2]) # y
        print(dummyString[-4:]) # Evolution ary2
        print(len(dummyString))

    def lists(self):
        # Slicing: [start (incl):stop (excl):step]
        nums = [0, 1, 2, 3, 4, 5]
        print(nums[::-1])
        print(nums[::2])
        print(nums[0]) # 1
        print(nums[-1]) # 5
        print(nums[1:4]) # [2, 3, 4])
        print(nums[::2]) # [1, 3, 5] every other element
        nums.append(6) # add to end of list
        newList = nums[:] # creates a copy of the list
        print(id(newList)) # different memory address
        print(id(nums) == id(newList)) # False

        print ( [x*x for x in nums if x % 2 == 0] ) # list comprehension

        nums.sort(key=lambda x: -x) # sort in reverse order
        print(sorted(nums, reverse=True)) # returns a new sorted list
        for a, b in zip(nums, sorted(nums)):
            print(a, b)
        
        for index, value in enumerate(nums):
            print(index, value)
    
    def dictionaries(self):
        collection = {
            "name": "John",
            "age": 30,
            "city": True
        }
        collection.keys()
        collection.values()
        for key, value in collection.copy().items():
            print(f"{key}: {value}")
            del collection[key]

        if "blah" in {"blah", "bleh", "bluh"}:
            print("valid")

        od = OrderedDict() # maintains insertion order, can also be used as a regular dict
        od.move_to_end("key", last=False) # move key to the beginning of the ordered dict
        od.popitem(last=False) # remove and return the first item in the ordered dict

    def sets(self):
        a, b = {1, 2, 3}, {3, 4, 5}
        print(a | b) # union
        print(a & b) # intersection
        print(a - b) # difference
        print(a ^ b) # symmetric difference
        print(3 in a) # True
        print(4 in a) # False
        #tuple(sorted([nums[i], nums[j], nums[k]]))

    def flowControl(self):
        m, n, o = 1, 2, 3
        if m >= 10:
            print("x is greater than or equal to 10")
        elif m > 5:
            print("x is greater than 5 but less than 10")
        else:
            print("x is less than 10")

        arr = [20, 30, 40, 50]
        for i in range(len(arr)): # i is the index
            continue

        for i in ["a", "b", "c"]: # i is the element
            break

        for index, value in enumerate([]):
            pass
        else: # else block executes after for loop completes without break
            print("Loop completed without break")

        x = 0
        match x: # Can also unpack variables
            case 0:
                print("x is zero")
            case 2 | 3 | 4:
                print("x is 2, 3, or 4")
            case _:
                print("x is something else")
        
        try:
            x = 1 / 0
        except Exception as e:
            print(f"An error occurred: {e}")
            e.add_note("This is a note about the exception") # add additional information to the exception
            raise(e) # re-raise the exception after handling it
        except:
            print("An error occurred")
        finally:
            print("This will always execute")

    def heapq(self):
        import heapq # min-heap by default
        nums = [5, 2, 9, 1, 5, 6]
        heapq.heapify(nums) # transforms list into a heap in-place
        heapq.heappush(nums, 0) # add an element to the heap
        smallest = heapq.heappop(nums) # remove and return the smallest element
    
    def deque(self):
        from collections import deque
        d = deque([1, 2, 3])
        d.append(4) # add to the right end
        d.appendleft(0) # add to the left end
        d.pop() # remove from the right end
        d.popleft() # remove from the left end

if __name__ == "__main__":
    main()