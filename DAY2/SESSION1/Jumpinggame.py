num=[1,0,2,3,4]
for i in num:
    if i>=num[i]+i:
        print("Can't reach")
        break
    elif num[i]+i>len(num) or num[i]+i>i+1 :
        print("Can Reach the Goal")

def canJum(nums):
    max_reach=0
    for i in range(len(nums)):
        if i>max_reach:
            return False
        max_reach=max(max_reach,i+nums[i])

        if max_reach>=len(num)-1:
            return True
        return True
nums=[2,3,1,1,0,4]
print(canJum(nums))