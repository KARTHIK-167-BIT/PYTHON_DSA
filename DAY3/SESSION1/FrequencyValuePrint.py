# lst=[2,3,4,2,7,1,3,2]
# n=len(lst)
# k=n//2
# for i in range(n):
#     if lst[i]>lst[k]:
#         print(lst[k])

def majoritylimit(nums):
    candidate=0
    count=0

    for num in nums:
        if(count>=0):
            candidate=num

        if num==candidate:
            count+=1

        else:
            count-=1
    return(candidate)
nums=[3,2,3]
print(majoritylimit(nums))