#%% 01 sum and product
def fact_iter(n):
    """assumes n an int>=0"""
    answer=1
    while n>1:
        answer*=n
        n-=1
    return answer


# here operations are 
# 1 outside
# 5 inside loop because loop go till n (5n)
# 1 outside
#now lets take all in one line 1+5n+1
#now remove the constants 5n
#now remove multiple n so answer will be O(n)


# simple examples
# n^2 + 2n +2 = O(n^2)
# n^2 + 10000n + 3^1000 = O(n^2)
# log(n)+n+4=O(n)
# 0.0001*n*log(n)+300n=O(nlog(n)) 
# 2n^30 + 3^n = 3^n

#Types of Order of growth
# 1.constant        best if possible to get constant
# 2.linear          best after logarithm
# 3.quadratic       best after linear
# 4.logarithmic     best after constant
# 5.nlogn           worst but before exponential
# 6.exponential     worst

# %%2. sum and product
L=[1,2,3,4,5]
sum=0
for i in L:
    sum=sum+i
print(sum)

product=1
for i in L:
    product=product*i
print(product)

"""
GOAL: Calculate total operations and Big-O order of growth for n = len(L).

LINE-BY-LINE COUNT:
- L = [1, 2, 3, 4, 5]     -> 1 op (or n ops to populate)
- sum = 0                 -> 1 op
- for i in L:             -> n ops (loop fetch)
    sum = sum + i         -> 2n ops (1 '+' and 1 '=' per iteration)
- print(sum)              -> 1 op
- product = 1             -> 1 op
- for i in L:             -> n ops (loop fetch)
    product = product * i -> 2n ops (1 '*' and 1 '=' per iteration)
- print(product)          -> 1 op

TOTAL OPERATIONS:
  T(n) = 1 + 1 + n + 2n + 1 + 1 + n + 2n + 1 = 6n + 5
  For n = 5: T(5) = 6(5) + 5 = 35 ops
  (Counting list creation as n ops gives T(n) = 7n + 4)

BIG-O DERIVATION:
  1. Drop additive constants:       6n + 5  -->  6n
  2. Drop multiplicative constants: 6n      -->  n
  => Time Complexity = O(n) (Linear Time)

KEY RULE:
  Sequential loops ADD, they don't multiply:
  O(n) + O(n) = O(2n) = O(n)
"""


#%% 3. Nested Loops (All Pairs) — Time Complexity: O(n^2)
"""
LINE-BY-LINE COUNT (n = len(L)):
- L = [1, 2, 3, 4, 5]           -> 1 op
- for i in L:                   -> n ops (outer loop)
    for j in L:                 -> n * n = n^2 ops (inner loop)
        print('({},{})'.format) -> n^2 ops (inside inner loop; 2n^2 if splitting format + print)

TOTAL OPERATIONS:
  T(n) = 1 + n + n^2 + n^2 = 2n^2 + n + 1
  For n = 5: T(5) = 2(25) + 5 + 1 = 56 ops

BIG-O DERIVATION:
  1. Drop lower-order & constant terms: 2n^2 + n + 1  -->  2n^2
  2. Drop constant multiplier:          2n^2          -->  n^2
  => Time Complexity = O(n^2) (Quadratic Time)

KEY RULE:
  Nested loops MULTIPLY: O(n) * O(n) = O(n^2)
"""

L=[1,2,3,4,5]
for i in L:
    for j in L:
        print('({},{})'.format(i,j))

#1+n*n+1
#1+n^2+1
#n^2 contant cancel

#%%4.Linear search
L=[1,2,3,4,5]
for i in range(len(L)):
    print(L[i])
#1+n+n=O(n)




# %%5. int to string
def intToStr(i):
    digits='0123456789'
    if i==0:
        return '0'
    result = ""
    while i>0:
        result = digits[i%10]+result
        i=i//10
    return result

#1+1+1+1++log(n)*7= O(log(n))
# %%6.Nested Linear + Doubling Loop — Time Complexity: O(n log n)
n = 1000
i, j, k = 0, 0, 0

i = n // 2
while i <= n:
    j = 2
    while j <= n:
        k = k + n // 2
        j = j * 2
    i = i + 1

print(k)

# 1 + 3 + 2 + (n/2 + 1) * (1 + log2(n) * (3 + 2) + 2) + 1 = O(n log n)
# %%7.Binary Search

#O(log(n))

#%% 8. Triangular Nested Loops (Unique Pairs) — Time Complexity: O(n^2)
"""
LINE-BY-LINE COUNT (n = len(L)):
- L = [1, 2, 3, 4, 5]          -> 1 op
- for i in range(0, len(L)):   -> n iterations
    for j in range(i+1, len(L)):
      i=0: n-1 times
      i=1: n-2 times
      ...
      i=n-1: 0 times
      Total inner iterations = (n-1) + (n-2) + ... + 1 = n(n-1)/2
    print('{},{}'.format(...)) -> n(n-1)/2 times

TOTAL OPERATIONS (1 op per line):
  T(n) = 1 + n + n(n-1)/2 + n(n-1)/2 = n^2 + 1
  For n = 5: prints 5*4/2 = 10 unique pairs

BIG-O DERIVATION:
  Drop constant (+1) and any multiplier:
  => Time Complexity = O(n^2)  (Quadratic Time)

KEY RULE:
  Even when the inner loop shrinks (j starts at i+1), the sum
  1 + 2 + ... + (n-1) = n(n-1)/2 is STILL O(n^2).
"""

L = [1, 2, 3, 4, 5]
for i in range(0, len(L)):
    for j in range(i + 1, len(L)):
        print('{},{}'.format(L[i], L[j]))
#%% 7. Two-List Nested Loop — Time Complexity: O(a * b)
"""
LINE-BY-LINE COUNT (a = len(A), b = len(B)):
- A = [1, 2, 3, 4]          -> 1 op
- B = [2, 3, 4, 5, 6]       -> 1 op
- for i in A:               -> a iterations
    for j in B:             -> a * b iterations
        if i < j:           -> a * b ops (comparison)
            print(...)      -> up to a * b ops (worst case)

TOTAL OPERATIONS (worst case, 1 op per line):
  T(a, b) = 1 + 1 + a + a*b + a*b + a*b = 3ab + a + 2

BIG-O DERIVATION:
  Drop lower-order terms and constants:
  => Time Complexity = O(a * b)  [or O(n * m)]

KEY RULE:
  Two DIFFERENT input lists -> keep two separate variables O(a * b).
  Only write O(n^2) if both lists have equal length (a = b = n).
"""

A = [1, 2, 3, 4]
B = [2, 3, 4, 5, 6]
for i in A:
    for j in B:
        if i < j:
            print('({},{})'.format(i, j))
# %%10.Three Nested Loops (Third Loop Fixed at 10,000) — Time Complexity: O(a * b)
A=[1,2,3,4]
B=[2,3,4,5]
for i in A:
    for j in B:
        for k in range(10000):
            print('({},{})'.format(i,j))

#1+1+(A*(A*B*(A*B*10000*k+A*B*10000*k)))=O(A*B)
#10000k is ignore because it constant

#%% 11. In-Place List Reversal — Time Complexity: O(n)
L=[1,2,3,4,5]
for i in range(0,len(L)//2):
    other=len(L)-i-1
    temp=L[i]
    L[i]=L[other]
    L[other]=temp
print(L)
#1+(n/2*(3+1+1))+1=O(n)