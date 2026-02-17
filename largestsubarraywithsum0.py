def largest(arr):
    n=len(arr)
    largest=0
    for i in range(n):
        sum=0
        for j in range(i+1,n):
            sum+=arr[j]
            if sum==0:
                largest=max(largest,j-i+1)
    return largest
arr=[1,2,-3,3,-1,2,-2]
print(largest(arr))
