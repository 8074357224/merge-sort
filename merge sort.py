def merge(arr,low,mid,high):
    temp=[]
    l,r=low,mid+1
    while l<=mid and r<=high:
        if arr[l]<=arr[r]:
            temp.append(arr[l])
            l+=1
        else:
            temp.append(arr[r])
            r+=1
    while l<=mid:
        temp.append(arr[l])
        l+=1
    while r<=high:
        temp.append(arr[r])
        r+=1
    for i in range(low,high+1):
        arr[i]=temp[i-low]
        
def mergesort(arr,low,high):
    if low>=high:
        return
    mid=(low+high)//2
    mergesort(arr,low,mid)
    mergesort(arr,mid+1,high)
    merge(arr,low,mid,high)
arr=list(map(int,input().split()))
low=0
high=len(arr)-1
mergesort(arr,low,high)
print(arr)