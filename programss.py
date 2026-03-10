#1. Check if number is Prime or not 
n=int(input())
print("Prime" if n>1 and all(n%i for i in range(2,n)) else "Not Prime)

#2. Pythagorean Triplets
      n = int(input())
for a in range(1,n):
    for b in range(a,n):
        for c in range(b,n):
            if a*a + b*b == c*c:
                print(a,b,c)
                
#3. Problem statement- Write function to solve : a^3+a^2b+2a^b+2ab^2+ab^2+b^3
def solve(a, b):
    return a**3 + a**2*b + 2*a**b + 2*a*b**2 + a*b**2 + b**3

a = int(input("Enter a: "))
b = int(input("Enter b: "))

print("Result =", solve(a, b))

#4. Rotate 2D matrix by 90 degrees
n = 3
mat = [[1,2,3],
       [4,5,6],
       [7,8,9]]

res = [[0]*n for _ in range(n)]

for i in range(n):
    for j in range(n):
        res[j][n-1-i] = mat[i][j]

for r in res:
    print(r)

#5. Implement Binary Search to find target value
def bs(a,x):
    l,h=0,len(a)-1
    while l<=h:
        m=(l+h)//2
        if a[m]==x:return m
        elif a[m]<x:l=m+1
        else:h=m-1
    return -1

 #6. From a given set of array , print number of times eacgh integer occured
 arr = [1, 2, 2, 3, 1, 4, 2]

count = {}

for i in arr:
    count[i] = count.get(i, 0) + 1

for key, value in count.items():
    print(key, "occurs", value, "times")

#7.  Trasverse the matrix in a spiral format    
    a=[[1,2,3],[4,5,6],[7,8,9]]
res=[]
while a:
    res+=a.pop(0)
    a=list(zip(*a))[::-1]
print(res)

#8. Given an array, find secon smallest and second largest element in the array. Pint -1 if either does not exist.
  def find_elements(arr):
    arr = list(set(arr))   # remove duplicates
    
    if len(arr) < 2:
        return -1
    
    arr.sort()
    second_smallest = arr[1]
    second_largest = arr[-2]
    
    return second_smallest, second_largest


arr = list(map(int, input("Enter numbers: ").split()))

result = find_elements(arr)

if result == -1:
    print(-1)
else:
    print("Second Smallest:", result[0])
    print("Second Largest:", result[1])

 #9. Merge all overlapping intervals.
     Input- Intervals: [[1,3],[2,6],[8,10],[15,18]]
     intervals = [[1,3],[2,6],[8,10],[15,18]]
intervals.sort()
merged = []
for i in intervals:
    if not merged or merged[-1][1] < i[0]:
        merged.append(i)
    else:
        merged[-1][1] = max(merged[-1][1], i[1])
print(merged)

#10.  To check if two matrices are identical or not
    def are_identical(mat1, mat2):
    if len(mat1) != len(mat2) or len(mat1[0]) != len(mat2[0]):
        return False
    for i in range(len(mat1)):
        for j in range(len(mat1[0])):
            if mat1[i][j] != mat2[i][j]:
                return False
    return True

matrix1 = [[1,2,3],[4,5,6],[7,8,9]]
matrix2 = [[1,2,3],[4,5,6],[7,8,9]]

print("Identical" if are_identical(matrix1, matrix2) else "Not Identical")

#11.

      
