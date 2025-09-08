def merge_sort(nums):
    if len(nums)<=1:
     return nums
    mid=len(nums)//2
    left=nums[:mid]
    right=nums[mid:]
    
    sortedleft=merge_sort(left)
    sortedright=merge_sort(right)
    
    return merge(sortedleft,sortedright)
    
def merge(left,right):
    result=[]
    i,j=0,0
    while i<len(left) and j<len(right):
        if left[i]<=right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
    
unsortedArr = [3, 7, 6, -10, 15, 23.5, 55, -13]
sortedArr = merge_sort(unsortedArr)
print("Sorted array:", sortedArr)