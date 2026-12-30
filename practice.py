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
# extend
# negative indexing
# slicing 
# merge

import ctypes 
class MeraList:
    #initial empty array
    def __init__(self):
        self.size=1
        self.n=0
        #calling __make_array method
        self.A=self.__make_array(self.size)

    #magic method for len
    def __len__(self):
        return self.n
    
    #dunder methor to print
    def __str__(self):
        result=""
        for i in range(self.n):
            result=result+","+str(self.A[i])

        return "["+result[1:]+"]"

    #magic method for indexing
    def __getitem__(self, index):
        #negative indexing
        if index>0:
            index+=self.n

        #positive indexing
        if 0<=index<self.n:
            return self.A[index]
        else:
            return "Index Out or Range"
    
    #magic method for deliting item
    def __delitem__(self, pos):
        if pos<=self.n:
            for i in range(pos,self.n-1):
                self.A[i]=self.A[i+1]

            self.n=self.n-1

    #method to append
    def append(self,item):
        if self.n==self.size:
            # resize
            self.__resize(self.size*2)
        # append 
        self.A[self.n]=item
        self.n=self.n+1

    #method to pop element
    def pop(self):
        if self.n==0:
            print("Empty List")
        else:
            self.n=self.n-1

    #method to clear all elements
    def clear(self):
        self.n=0
        self.size=1

    #method to find
    def find(self,temp):
        for i in range(self.n):
            if temp==self.A[i]:
                return i
            else:
                return "not found"

    #method to insert
    def insert(self,pos,val):
        if(self.n==self.size):
            self.__resize(self.size*2)
        for i in range(self.n,pos,-1):
            self.A[i]=self.A[i-1]
           
        self.A[pos]=val
        self.n=self.n+1

    #method to remove
    def remove(self,val):
        pos=self.find(val)

        if type(pos)==int:
            self.__delitem__(pos)
        else:
            return pos

    def extend(self,iteratable):
        if iteratable is self:
            iteratable=[self.A[i] for i in range(self.n)]
        for item in iteratable:
            self.append(item)
    
            

    #method with private to resize array(new array)
    def __resize(self,new_capacity):
        #new fixed array
        B=self.__make_array(new_capacity)
        self.size=new_capacity

        #transfering elements from A to B
        for i in range(self.n):
            B[i]=self.A[i]

        #refering A to B
        self.A=B

    def __make_array(self,capacity):
        return (capacity*ctypes.py_object)()
L=MeraList()
print(type(L))
print(L)
print(len(L))
L.append(1)
L.append("hello")
L.append("world")
print(L)
print(L[1])
print(L[5])
print(L[0])
print(L[-1])
L.pop()
print(L)
# L.clear()
print(L)
print(L.find(1))
print(L.find(2))
L.insert(1,5)
print(L)
del L[1]
print(L)
L.remove(1)
print(L)
L.remove(1)
print(L)
L2=[1,2,3,4,5]
L.extend(L2)
print(L)
print(L[-1])
# %%
