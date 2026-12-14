def find_duplicates(numbers):

    char_count = {}

    for num in numbers:

        if num in char_count:
            char_count[num] += 1

        else:
            char_count[num] = 1

    duplicates = []

    for num in char_count:

        if char_count[num] > 1:
            duplicates.append(num)

    return duplicates


numbers = [1, 2, 3, 4, 2, 5, 3, 6, 1]

print(find_duplicates(numbers))

#approach using sets

def find_duplicates(numbers):
    seen = set()
    duplicates = set()

    for nums in numbers:
        if nums not in seen:
            duplicates.add(nums)
        else:
            seen.add(nums)


    return list(duplicates)