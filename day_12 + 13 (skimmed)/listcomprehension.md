# Day 13 (List Comprehensions) - 3 minutes:
What: Shortcut for creating lists.

# Old way:
pythonnumbers = []
for i in range(10):
    numbers.append(i * 2)

# List comprehension way:
pythonnumbers = [i * 2 for i in range(10)]

# With conditions:
pythonevens = [i for i in range(10) if i % 2 == 0]
returns: [0, 2, 4, 6, 8]

That's it. It's just a fancy one-liner for loops that create lists. Nice to have, not critical.

You can skip doing exercises for these. Just be aware they exist. When you see import random or [x for x in list] in code, you'll know what it means.