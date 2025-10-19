# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]

# Level 2
print(A.union(B))
print(A.intersection(B))
print(A.issubset(B))
print(A.isdisjoint(B))
print(A.symmetric_difference(B))
A.update(B)
B.update(A)
print(A)
print(B)
del(A)
del(B)

# Level 3
print(len(age)) # 1
print(len(set(age)))

string = 'I am a teacher and I love to inspire and teach people.' # 3
print(set(string.split(' ')))