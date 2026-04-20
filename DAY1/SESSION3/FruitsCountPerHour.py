p=[3,6,7,11]
h=8

left=1
right=max(p)
answer=right

while left<=right:
    mid=(left+right)/2
    total_hours=0
    for i in p:
        total_hours+=(i+mid-1)//mid

    if total_hours<=h:
        answer=mid
        right=mid-1
    else:
        left=mid+1
print(answer)
