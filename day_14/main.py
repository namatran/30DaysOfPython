from countries_data import countries_data

sorted_by_name = sorted(countries_data, key = lambda c: c['name'])

sorted_by_capital = sorted(countries_data, key = lambda c: c['capital'])

sorted_by_population = sorted(countries_data, key = lambda c: c['population'])

print(sorted_by_name)
print(sorted_by_capital)
print(sorted_by_population)

# Sort out the ten most spoken languages by location.


# Sort out the ten most populated countries.
sorted_list = sorted(countries_data, key=lambda c: c['population'], reverse=True)

top_10_populated = sorted_list[:-10]

for country in top_10_populated:
    print(country['name'], country['population'])