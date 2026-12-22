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

#%% 12. Recursive Factorial — Time Complexity: O(n)
"""
LINE-BY-LINE COUNT (per call):
- if n == 1:                  -> 1 op (comparison)
-   return 1                  -> 1 op (base case)
- else:
-   return n * factorial(n-1) -> 3 ops (-, *, return) + recursive call T(n-1)

RECURRENCE RELATION:
  T(1) = 2                        (base case)
  T(n) = T(n - 1) + c             (where c ≈ 4 constant ops)

EXPANDING THE RECURRENCE:
  T(n) = T(n - 1) + c
       = T(n - 2) + 2c
       = ...
       = T(1) + (n - 1) * c
       = cn + (2 - c)
  For n = 5: 5 function calls (5 -> 4 -> 3 -> 2 -> 1)

BIG-O DERIVATION:
  Drop constants (c and 2 - c):
  => Time Complexity  = O(n)  (Linear Time)
  => Space Complexity = O(n)  (Call stack depth of n frames)

KEY RULE:
  One recursive call that decreases n by 1 each time -> T(n) = T(n-1) + O(1) -> O(n).
  (Note: Use if n <= 1: if you also want to handle factorial(0) = 1.)
"""

def factorial(n):
    if n == 1:
        return 1
    else:
        return n * factorial(n - 1)

print(factorial(5))
#%% 13. Recursive Fibonacci — Time Complexity: O(2^n)
"""
LINE-BY-LINE COUNT (per call):
- if n == 1 or n == 0:             -> ~3 ops (==, or, ==)
-   return 1                       -> 1 op (base case)
- else:
-   return fib(n-1) + fib(n-2)     -> ~4 ops (-, -, +, return) + T(n-1) + T(n-2)

RECURRENCE RELATION:
  T(0) = T(1) = O(1)
  T(n) = T(n - 1) + T(n - 2) + O(1)

RECURSION TREE (roughly doubles every level):
  Level 0: 1 call        (2^0)
  Level 1: 2 calls       (2^1)
  Level 2: 4 calls       (2^2)
  ...
  Level n: ~2^n calls    (2^n)
  Total calls <= 1 + 2 + 4 + ... + 2^n = 2^(n+1) - 1

BIG-O DERIVATION:
  => Time Complexity  = O(2^n)   (Exponential Time; tight bound is O(1.618^n))
  => Space Complexity = O(n)     (Max recursion call stack depth is n)

KEY RULE:
  - 1 recursive call  (n-1):        T(n) = T(n-1) + O(1)         -> O(n)
  - 2 recursive calls (n-1 & n-2):  T(n) = T(n-1) + T(n-2) + O(1) -> O(2^n)
"""

def fib(n):
    if n == 1 or n == 0:
        return 1
    else:
        return fib(n - 1) + fib(n - 2)

print(fib(6))  


#note : its roughly 1.7n because it doesn't create full nodes
#%% 14. Recursive Powers of 2 — Time Complexity: O(log n)
"""
LINE-BY-LINE COUNT (per call, n = num):
- if num < 1:              -> 1 op
- elif num == 1:           -> 1 op (+ print(1) + return 1 in base case)
- else:
    prev = power(num // 2) -> // (1) + = (1) + recursive call T(n/2)
    curr = prev * 2        -> * (1) + = (1)
    print(curr)            -> 1 op
    return curr            -> 1 op

RECURRENCE RELATION:
  T(1) = O(1)
  T(n) = T(n / 2) + c      (c ≈ 8 constant ops per call)

EXPANDING THE RECURRENCE:
  T(n) = T(n/2) + c
       = T(n/4) + 2c
       = ...
       = T(1) + c * log2(n)
  For n = 45: 45 -> 22 -> 11 -> 5 -> 2 -> 1 (6 calls, prints 1, 2, 4, 8, 16, 32)

BIG-O DERIVATION:
  Drop constants (T(1) and c):
  => Time Complexity  = O(log n)  (Logarithmic Time)
  => Space Complexity = O(log n)  (Call stack depth)

KEY RULE:
  1 recursive call that halves n each step -> T(n) = T(n/2) + O(1) -> O(log n).
"""

def power(num):
    if num < 1:
        return 0
    elif num == 1:
        print(1)
        return 1
    else:
        prev = power(num // 2)
        curr = prev * 2
        print(curr)
        return curr

power(45)
#%% 15. Manual Modulo Function — Time Complexity: O(1)
"""
LINE-BY-LINE COUNT:
- if b <= 0:            -> 1 op (comparison)
-   return -1           -> 1 op (skipped when b > 0)
- div = a // b          -> 2 ops (//, =)
- return a - div * b    -> 3 ops (*, -, return)

TOTAL OPERATIONS:
  T(a, b) = 1 + 2 + 3 = 6 ops  (when b > 0)
  T(a, b) = 1 + 1     = 2 ops  (when b <= 0)
  For mod(5, 3): div = 1, returns 5 - (1 * 3) = 2

BIG-O DERIVATION:
  No loops, no recursion; fixed number of arithmetic ops:
  => Time Complexity  = O(1)  (Constant Time)
  => Space Complexity = O(1)  (Only one local variable: div)
"""

def mod(a, b):
    if b <= 0:
        return -1
    div = a // b
    return a - div * b

print(mod(5, 3))  # 2


#%% 16. Sum of Digits — Time Complexity: O(log n)
"""
LINE-BY-LINE COUNT (n = num > 0, using //= 10):
- total = 0           -> 1 op
- while num > 0:      -> log10(n) iterations (num shrinks by 10x each step)
    total += num % 10 -> 3 ops (%, +, =)
    num //= 10        -> 2 ops (//, =)
- return total        -> 1 op

TOTAL OPERATIONS:
  T(n) = 1 + log10(n) * (1 + 3 + 2) + 1 = 6 * log10(n) + 2
  For n = 123: 3 iterations (123 -> 12 -> 1 -> 0), returns 6

BIG-O DERIVATION:
  Drop constants (+2 and *6):
  => Time Complexity  = O(log n)  (Logarithmic Time, base 10)
  => Space Complexity = O(1)      (Constant Space)

BUG FIX:
  Changed `num /= 10` (float division: 326 iters -> 6.666...) to `num //= 10`.
"""

def sum_digits(num):
    total = 0
    while num > 0:
        total += num % 10
        num //= 10
    return total

print(sum_digits(123))  # 6
#%% 17. Exponential Recurrence T(n) = 2T(n-1) — Time Complexity: O(2^n)
"""
RECURRENCE RELATION:
  T(n) = 2 * T(n - 1)   if n > 0
  T(0) = 1              otherwise

UNROLLING (BACK-SUBSTITUTION):
  T(n) = 2 * T(n - 1)
       = 2^2 * T(n - 2)
       = 2^3 * T(n - 3)
       = 2^k * T(n - k)

  Base case when n - k = 0  =>  k = n:
  T(n) = 2^n * T(0) = 2^n * 1 = 2^n

BIG-O DERIVATION:
  => Exact Closed Form: T(n) = 2^n
  => Time Complexity:   O(2^n)   (Exponential Time)
  => Space Complexity:  O(n)     (Max recursion call stack depth is n)

KEY RULE:
  Each call makes 2 sub-calls of size (n - 1) -> work doubles every level -> O(2^n).
"""

def exp_recurrence(n):
    if n <= 0:
        return 1
    return exp_recurrence(n - 1) + exp_recurrence(n - 1)

for n in range(5):
    print(f"T({n}) = {exp_recurrence(n)}")


#%% 18. Exponential Recurrence T(n) = 3T(n-1) — Time Complexity: O(3^n)
"""
RECURRENCE RELATION:
  T(n) = 3 * T(n - 1)   if n > 0
  T(0) = 1              otherwise

UNROLLING (BACK-SUBSTITUTION):
  T(n) = 3 * T(n - 1)
       = 3^2 * T(n - 2)
       = 3^3 * T(n - 3)
       = 3^k * T(n - k)

  Base case when n - k = 0  =>  k = n:
  T(n) = 3^n * T(0) = 3^n * 1 = 3^n

BIG-O DERIVATION:
  => Exact Closed Form: T(n) = 3^n
  => Time Complexity:   O(3^n)   (Exponential Time)
  => Space Complexity:  O(n)     (Max recursion call stack depth is n)

KEY RULE:
  Each call makes 3 sub-calls of size (n - 1) -> work triples every level -> O(3^n).
"""

def exp3_recurrence(n):
    if n <= 0:
        return 1
    return exp3_recurrence(n - 1) + exp3_recurrence(n - 1) + exp3_recurrence(n - 1)

for n in range(5):
    print(f"T({n}) = {exp3_recurrence(n)}")


#%% 19. Trick Recurrence T(n) = 2T(n-1) - 1 — Time Complexity: O(1)
"""
RECURRENCE RELATION:
  T(n) = 2 * T(n - 1) - 1   if n > 0
  T(0) = 1                  otherwise

UNROLLING (BACK-SUBSTITUTION):
  T(n) = 2 * T(n - 1) - 1
       = 2^2 * T(n - 2) - 2 - 1
       = 2^3 * T(n - 3) - 4 - 2 - 1
       = 2^k * T(n - k) - (2^k - 1)

  Base case when n - k = 0  =>  k = n:
  T(n) = 2^n * T(0) - (2^n - 1)
       = 2^n * 1 - 2^n + 1
       = 1

BIG-O DERIVATION:
  => Exact Closed Form: T(n) = 1
  => Time Complexity:   O(1)   (Constant Time — classic trick question!)

KEY CONTRAST:
  T(n) = 2T(n-1) + 1, T(0) = 1  ->  2^(n+1) - 1  ->  O(2^n)
  T(n) = 2T(n-1) - 1, T(0) = 1  ->  1            ->  O(1)
"""

def trick_recurrence(n):
    if n <= 0:
        return 1
    return 2 * trick_recurrence(n - 1) - 1

for n in range(5):
    print(f"T({n}) = {trick_recurrence(n)}")
    
#%% 20. Generating Power Set (All Subsets) — Time Complexity: O(n * 2^n)
"""
CONCEPT:
  Every element has 2 choices: INCLUDE or EXCLUDE.
  For n elements, there are 2^n total subsets.

RECURRENCE (decision tree):
  T(n) = 2 * T(n - 1) + c   =>  2^n leaf nodes

COST OF BUILDING OUTPUT:
  Each of the 2^n subsets is copied into `result`.
  Average subset size = n / 2  (worst case n)  =>  O(n) per subset

BIG-O DERIVATION:
  Total Time  = (2^n subsets) * O(n copy time) = O(n * 2^n)
  Total Space = O(n * 2^n) to store output  (O(n) auxiliary call stack)

EXAMPLE (nums = [1, 2, 3], n = 3):
  2^3 = 8 subsets:
  [], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]
"""

def power_set(nums):
    result = []

    def backtrack(index, current):
        if index == len(nums):
            result.append(current[:])   # O(n) copy at each of the 2^n leaves
            return
        # Choice 1: Include nums[index]
        current.append(nums[index])
        backtrack(index + 1, current)
        current.pop()
        # Choice 2: Exclude nums[index]
        backtrack(index + 1, current)

    backtrack(0, [])
    return result

nums = [1, 2, 3]
print(power_set(nums))