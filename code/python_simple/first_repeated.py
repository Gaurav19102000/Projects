def first_repeated(numbers):
    #seen = set()
    list = []

    for num in numbers:
        if num in list:
            return num
        else:
            list.append(num)

    return None


numbers = [4, 2, 7, 2, 8, 4, 3,3,9]

print(first_repeated(numbers))