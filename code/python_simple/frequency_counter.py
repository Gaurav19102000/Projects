def frequency_counter(text):
    char_count={}

    for char in text:
        if char in char_count:
            char_count[char]+=1
        else:
            char_count[char]=1

    return char_count
     
    most_common = none 
    highnumber = 0

    for i in char_count:
        if char_count[char] > highnumber:
            highnumber = char_count[char]
            most_common = char

 


text = "banana"

print(frequency_counter(text))
