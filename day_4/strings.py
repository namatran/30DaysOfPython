# String Concatenations - connect strings together
space = " "
company = "Thirty" + " " + "Days" + " " + "Of" + " " + "Python"
company = "Coding" + space + "For" + space + 'All'
print(company)

# String Methods
print(len(company))
print(company.upper())
print(company.lower())
print(company.capitalize())
print(company.title())
print(company.swapcase())

# Unpacking
print(company[0:6]) # Slice string first word [Inital, Final, Steps]

# More methods
print(company.index("Coding")) 
print(company.replace('Coding', 'Python'))
print(company.split()) # using space as separator
print("Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon".split(","))
print(company[-1])
print(''.join(word[0] for word in company.split())) # Create acronym/abbreviation - had to search this one up it turns it into a list then uses the index "word"

sentence = 'You cannot end a sentence with because because because is a conjunction'
print(sentence.index('because'))
print(sentence.rindex('because'))

result = sentence.replace("because because because", "") # remove "because because because" from sentence
print(result.replace("  ", " "))

print(company.endswith("Coding")) # Does ''Coding For All' end with a substring Coding?
print('   Coding For All      '.strip(" ")) # '   Coding For All      '  , remove the left and right trailing spaces in the given string.

library = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print("# ".join(library))

print('Name\tAge\tCountry\tCity')
print('Asabeneh\t250\tFinland\tHelsinki')
print('\\')



