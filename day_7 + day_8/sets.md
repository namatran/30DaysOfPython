The problem sets solve:
Imagine you're tracking all the techniques you've practiced across multiple sessions:
pythonsession1_techniques = ['arm bar', 'triangle', 'guard pass']
session2_techniques = ['arm bar', 'sweep', 'guard pass']
session3_techniques = ['triangle', 'arm bar', 'mount escape']

# Put them all together
all_techniques = session1_techniques + session2_techniques + session3_techniques
print(all_techniques)
# ['arm bar', 'triangle', 'guard pass', 'arm bar', 'sweep', 'guard pass', 'triangle', 'arm bar', 'mount escape']
See the problem? Lots of duplicates. "Arm bar" appears 3 times.
Sets automatically remove duplicates:
pythonunique_techniques = set(all_techniques)
print(unique_techniques)
# {'arm bar', 'triangle', 'guard pass', 'sweep', 'mount escape'}
Boom. Now you have a clean list of UNIQUE techniques you've practiced, with no repeats.
Another example - finding common stuff:
pythonmy_techniques = {'arm bar', 'triangle', 'kimura'}
opponent_techniques = {'triangle', 'kimura', 'heel hook'}

# What do we both know?
common = my_techniques & opponent_techniques
print(common)
# {'triangle', 'kimura'}
That's it. Sets are just collections that:

Automatically remove duplicates
Let you find what's in common, what's different, etc.

When would you use them?

"Show me all UNIQUE items in this list"
"What items appear in BOTH lists?"
"What's in list A but NOT in list B?"


Exercises: Level 3
1 Convert the ages to a set and compare the length of the list and the set, which one is bigger?
2 Explain the difference between the following data types: string, list, tuple and set
3 I am a teacher and I love to inspire and teach people. How many unique words have been used in the sentence? Use the split methods and set to get the unique words.