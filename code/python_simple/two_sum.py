def two_sum(numbers, target):

    for i in range(0,len(numbers)+1):
        for j in range(i+1,len(numbers)+1):
            if numbers[i]+numbers[j]== target:
                return [i,j]
    
    return None


numbers = [2, 7, 11, 15]
target = 9

print(two_sum(numbers, target))