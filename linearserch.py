def linearsearch(arr,key):
    for i in range(len(arr)):
        if(arr[i]==key):
            return i
    return -1

arr=[1,5,9,8,3,7,6,4,22]
key=9
result=linearsearch(arr,key)

if(result==-1):
    print("element is not found")
else:
    print("element is found at: ",result)
