def reverse_string(text):
    print(text[::-1])
    print(''.join(reversed(text)))
    reversed_text= ""
    for char in text:
        reversed_text = char + reversed_text
    return reversed_text

text = "coolie"
print(reverse_string(text))


def reverse_string1(text):
    i = len(text)-1
    reversed_text = ''

    while(i>=0):
        reversed_text += text[i]
        i-=1

    return reversed_text

print(reverse_string1(text))