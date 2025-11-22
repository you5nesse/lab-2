text = input("Entrez un mot ou une phrase : ")
print("la longueur est:",len(text))
print("votre texte en majuscule:",str.upper(text))
print("votre texte en minuscule:",str.lower(text))
print("inverse de votre texte est:",text[::-1])
inverse = text[::-1]
if text==inverse:
    print("la chaine est un palindrome")

