# isalpha() # check jo user ne iput diya he wo a-z ya A_Z ke bich me he ya nhi sirf ye letter hi access krta he aki sabko nhi krta 
ram = input("enter your input")
for chr in ram:
    if chr.isalpha():
        if chr.lower() in "aeiou":
            print(chr,"vowel")
        else:
            print(chr,"constant")
    else:
        print(chr,"invaid input")