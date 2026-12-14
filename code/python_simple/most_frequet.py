def most_frequent(numbers):
    frequency = {}

    # Step 1: Count each element
    for num in numbers:
        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1

    # Step 2: Find the element with the highest frequency
    most_common = None
    highest_count = 0

    for num in frequency:
        if frequency[num] > highest_count:
            highest_count = frequency[num]
            most_common = num

    return most_common


numbers = [1, 2, 3, 2, 4, 2, 5, 3]

print(most_frequent(numbers))