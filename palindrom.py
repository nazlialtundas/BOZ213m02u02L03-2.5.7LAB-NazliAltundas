#m02u02l03
text = input("Metin girin: ")

text = text.lower()

text = text.replace(" ", "")

if text == text[::-1]:
    print("It's a palindrome")
else:
    print(text)
