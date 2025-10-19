# Read what tuples are: Basically immutable lists (can't change after creation)
# Syntax: my_tuple = (1, 2, 3) vs my_list = [1, 2, 3]
# Key difference: Lists use [], tuples use (). Tuples can't be modified.
# When you'd use them: Storing fixed data that shouldn't change (coordinates, RGB colors, etc.)

nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')

# Divide into 2 lists
n = len(nordic_countries)
if n % 2 == 0:
    countries1 = nordic_countries[0:n//2]
    countries2 = nordic_countries[n//2:n]
    print(countries1)
    print(countries2)
else:
    countries1 = nordic_countries[0:n//2+1]
    countries2 = nordic_countries[n//2+1:n]
    print(countries1)
    print(countries2)


print('Estonia' in nordic_countries)
print('Iceland' in nordic_countries)