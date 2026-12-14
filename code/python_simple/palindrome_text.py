def is_palindrome(text):

    if text == text[::-1]:
        print("Palindrome")
    else:
        print("Not a palindrome")


text = "madam"
is_palindrome(text)

#without slicing

def is_palindrome(text):

    reversed_text = ""

    for char in text:
        reversed_text = char + reversed_text

    if text == reversed_text:
        return True
    else:
        return False


text = "madam"

print(is_palindrome(text))


def is_palindrome1(text):
    left = 0
    right = len(text)-1

    while left < right:
        if text[left] == text[right]:
            return True
        
        left+=1
        right-=1
    
    return False
print(is_palindrome1("artificial"))