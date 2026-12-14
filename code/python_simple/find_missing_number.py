def find_missing_number(numbers):
    n = len(numbers)+1

    expected_sum = n*(n+1)//2

    actual_sum = sum(numbers)

    missing_number = expected_sum - actual_sum


    return missing_number

numbers = [1, 2, 3, 5, 6, 7]

print(find_missing_number(numbers))


#other loop approach

def missing_number(numbers):
    n= len(numbers) +1

    for i in (0,n+1):
        if i not in numbers:
            return i

    return None