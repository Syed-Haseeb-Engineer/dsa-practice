#%%example of dynamic array
import sys
L=[]
print(sys.getsizeof(L))
L.append('Hello')
print(sys.getsizeof(L))
L.append("World")
print(sys.getsizeof(L))
L.append("1")
print(sys.getsizeof(L))
L.append(2)
print(sys.getsizeof(L))
L.append(3)
print(sys.getsizeof(L))


# %% example of dynamic memory using loop
import sys
L=[]
for i in range(100):
    print(i,sys.getsizeof(L))
    L.append(i)



# %%creating list using c array in python
#step we use to create this program
#1.create list [D]
#2.len[D]
#3.append[D]
#4.print
#5.indexing
#6.pop
#7.clear
#8.find
#9.insert
#10.delete
#11.remove

# need to solve by myself
#sort/min/max/sum
# extend
# negative indexing
# slicing 
# merge

import ctypes # it use to create datatype like c programming

class MeraList:
    def __init__(self): #self is nothing but object of own class.
        self.size=1
        self.n=0
        #create a C type array with size=self.size
        self.A=self.__make_array(self.size)
    
    #len magic function
    def __len__(self): #magic method/dunder method
        return self.n

    #magic method
    def __str__(self):
        #output should be [1,3,3]
        result = ''
        for i in range(self.n):
            result=result+str(self.A[i])+','
        return '['+result[:-1]+']'

    #Tried gemini suggestion to reduce O(n^2) to O(n)
    # def __str__(self):
    #     parts = [str(self.A[i]) for i in range(self.n)]
    #     return "[" + ",".join(parts) + "]"


    # def __getitem__(self, index):
    #     if index<0:         #negative indexing
    #         index+=self.n
    #     if 0<=self.n:
    #         return self.A[index]
    #     else:
    #         return "IndexError - Index Out of Range"
    
    #below one is from gemini
    def __getitem__(self,index):
        if isinstance(index,slice):
            start,stop,step=index.indices(self.n)
            result = MeraList()
            for i in range(start,stop,step):
                result.append(self.A[i])
            return result
        if isinstance(index,int):
            if index<0:
                index+=self.n
            if 0<=index<self.n:
                return self.A[index]
            raise "IndexError - Index Out of Range"
        raise TypeError("List indices must be integers or slices")

    def __delitem__(self, pos):
        #delete
        if 0<=pos<self.n:
            for i in range(pos,self.n-1):
                self.A[i]=self.A[i+1]

            self.n=self.n-1

    def __add__(self,other):
        return self.merge(other)
            
    #append method
    def append(self,item): #note method is whatever in class. function means outside of class
        if self.n==self.size:
            #resize
            self.__resize(self.size*2) #creating and calling resize function


        #append
        self.A[self.n]=item
        self.n=self.n+1

    def pop(self):
        if self.n==0:
            return "Empty List"
        else:
            print("going to pop",self.A[self.n-1])
            self.n=self.n-1

    def clear(self):
        self.n=0
        self.size=1

    #note in build in python list find is not available
    def find(self,item):
        for i in range(self.n):
            if self.A[i]==item:
                return i

        return "ValueError-not in list"

    def insert(self,pos,item):
        if self.n==self.size:
            self.__resize(self.size*2)
        for i in range(self.n,pos,-1):
            self.A[i]=self.A[i-1]

        self.A[pos]=item
        self.n=self.n+1

    def remove(self,item):
        pos=self.find(item)

        if type(pos)==int:
            #delete
            self.__delitem__(pos)
        else:
            return pos

    #gemini generated need to understand    
    def extend(self, iterable):
        if iterable is self: #comparing memory location
            iterable = [self.A[i] for i in range(self.n)]
        for item in iterable:
            self.append(item)

    def merge(self,other):
        merged=MeraList()
        for i in range(self.n):
            merged.append(self.A[i])
        if isinstance(other,MeraList):
            for i in range(other.n):
                merged.append(other[i])
        try:
            iterator=iter(other)
        except TypeError as exc:
            raise TypeError("Can only merge Meralist with another Meralist or iterable")
        for item in iterator:
            merged.append(item)
        return merged

    def __resize(self,new_capacity):
        #create a new array with new capacity
        B=self.__make_array(new_capacity)#callling make array method
        self.size=new_capacity

        #copy the content of A to B
        for i in range(self.n):
            B[i]=self.A[i]

        #reassing A
        self.A=B

    def __make_array(self,capacity):
        #creates a C type array (static,referential) with size capacity
        return (capacity*ctypes.py_object)()

    #below is copied from gemini
    def min(self):
        if self.n == 0:
            raise ValueError("min() arg is an empty MeraList")
        current_min = self.A[0]
        for i in range(1, self.n):
            if self.A[i] < current_min:
                current_min = self.A[i]
        return current_min

    def max(self):
        if self.n == 0:
            raise ValueError("max() arg is an empty MeraList")
        current_max = self.A[0]
        for i in range(1, self.n):
            if self.A[i] > current_max:
                current_max = self.A[i]
        return current_max

    def sum(self, start=0):
        total = start
        for i in range(self.n):
            total += self.A[i]
        return total

    def sort(self, reverse=False):
        def _merge_sort(arr):
            if len(arr) <= 1:
                return arr
            mid = len(arr) // 2
            left = _merge_sort(arr[:mid])
            right = _merge_sort(arr[mid:])
            return _merge(left, right)

        def _merge(left, right):
            merged = []
            i = j = 0
            while i < len(left) and j < len(right):
                cond = (right[j] < left[i]) if reverse else (left[i] <= right[j])
                if cond:
                    merged.append(left[i])
                    i += 1
                else:
                    merged.append(right[j])
                    j += 1
            merged.extend(left[i:])
            merged.extend(right[j:])
            return merged

        items = [self.A[i] for i in range(self.n)]
        sorted_items = _merge_sort(items)
        for i, item in enumerate(sorted_items):
            self.A[i] = item
L=MeraList()
type(L)
print(L)



print(len(L)) #to get len we use len magic function

L.append('hello')
L.append(3.4)
L.append(True)
L.append(100)
L.append(45)

print(len(L))
print(L)          # calls str(L) -> L.__str__() -> writes to stdout
# print(str(L))     # explicit str() conversion, same result
# print(L.__str__())# direct call (avoid in normal code; prefer print/str)
print(L[0])
L.pop()
print(L)
# L.clear()
print(L)
print(L.find(100))
L.insert(0,90)
print(L)
del L[3]
print(L)
L.remove(3.4)
print(L)
L2=[1.2,3,5,6]
L.extend(L2)
print(L)
print(L[-1])#negative indexing
print(L.merge(L2)) #merge
print(L+L2)
print(L[0:7]) #slicing

#gemini generated
print("gemini generated")
nums = MeraList()
for x in [40, 10, 30, 20]:
    nums.append(x)

print("Before sort:", nums)          # [40,10,30,20]
print("Min:", nums.min())            # 10
print("Max:", nums.max())            # 40
print("Sum:", nums.sum())            # 100
print("Sum + 5:", nums.sum(5))        # 105

nums.sort()                          # mutates nums in place; returns None
print("Sorted asc:", nums)           # [10,20,30,40]

nums.sort(reverse=True)              # descending in place
print("Sorted desc:", nums)          # [40,30,20,10]

# L = MeraList()          #──▶ __init__ (size=1, n=0, A=[<1 slot>])
# print(L)                #──▶ __str__  ──▶ "[]"
# print(len(L))           #──▶ __len__  ──▶ 0
# L.append(...) x5        #──▶ normal method (resizes 1→2→4→8 via __make_array / __resize)
# print(len(L))           #──▶ __len__  ──▶ 5
# print(L)                #──▶ __str__  ──▶ "[hello,3.4,True,100,45]"
# print(L[0])             #──▶ __getitem__(0) ──▶ "hello"
# L.pop()                 #──▶ normal method (n: 5 → 4)
# print(L)                #──▶ __str__  ──▶ "[hello,3.4,True,100]"
# L.insert(0, 90)         #──▶ normal method (n: 4 → 5)
# del L[3]                #──▶ __delitem__(3) (shifts left, n: 5 → 4)
# L.remove(3.4)           #──▶ find(3.4) → __delitem__(pos) (n: 4 → 3)
# %%
import ctypes

capacity =3
raw_array=(capacity * ctypes.py_object)()
raw_array[1]=1
print(raw_array[1])

#ctypes is a module which is used to create dynamic array/list in python
#ctypes.py_object is used to point to memory address
#(capacity*ctypes.py_object) is create array of capacity value. means instead of multiplying it create pointers of capacity value in memory
#() at last it used to call the fucation
# %%

