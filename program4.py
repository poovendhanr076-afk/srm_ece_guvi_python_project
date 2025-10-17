a = input("Enter a word: ")
is_palindrome = True  
for i in range(len(a) // 2):
    if a[i] != a[-(i + 1)]:
        is_palindrome = False
        break
if is_palindrome:
    print("It's a palindrome!")
else:
    print("It's not a palindrome.")
