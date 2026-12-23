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


import ctypes # it use to create datatype like c programming

class MeraList:
    def __init__(self):
        self.size=1
        self.n=0
        #create a C type array with size=self.size
        self.A=self.__make_array(self.size)
    
    #len magic function
    def __len__(self):
        return self.n

    #magic method
    def __str__(self):
        #output should be [1,3,3]
        result = ''
        for i in range(self.n):
            result=result+str(self.A[i])+','
        return '['+result[:-1]+']'

    #append function
    def append(self,item):
        if self.n==self.size:
            #resize
            self.__resize(self.size*2) #creating and calling resize function


        #append
        self.A[self.n]=item
        self.n=self.n+1

    def __resize(self,new_capacity):
        #create a new array with new capacity
        B=self.__make_array(new_capacity)#callling make array function
        self.size=new_capacity

        #copy the content of A to B
        for i in range(self.n):
            B[i]=self.A[i]

        #reassing A
        self.A=B

    def __make_array(self,capacity):
        #creates a C type array (static,referential) with size capacity
        return (capacity*ctypes.py_object)()
L=MeraList()
type(L)
print(L)



print(len(L)) #to get len we use len magic function

L.append('hello')
L.append(3.4)
L.append(True)
L.append(100)

print(len(L))
print(L)
# %%
