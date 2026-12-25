def ChkVowel(ch):
    if ch in "aeiouAEIOU":
        print("Vowel")
    else:
        print("Consonant")


while True:
    ch = input("Enter one letter: ")

    if len(ch) == 1 and ch.isascii() and ch.isalpha():
        break

    print("Please enter one English letter.")


ChkVowel(ch)