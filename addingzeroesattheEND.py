# append all the zeroes at the end of the list
'''
# lst = [1,2,0,3,0,4,0,5]
lst = [1,1]
result=[]
counter =0
for  i in range(len(lst)):
    if(lst[i]==0):
        counter+=1
    else:
        result.append(lst[i])

while counter>0:
    result.append(0)
    counter-=1
print(counter)
print(result)
'''

arr = [1, 2, 0, 3, 0, 4, 0, 5]
n = len(arr)
count = 0
for i in range(n):
    if (arr[i] != 0):
        arr[count] = arr[i]
        count += 1

while (count < n):
    arr[count] = 0
    count+=1


print(arr)
print(count)
