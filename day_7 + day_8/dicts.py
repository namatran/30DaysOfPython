dog = {}
dog['name'] = 'doggo'
dog['breed'] = 'pug'

print(dog)

student_dict = {}
student_dict['first_name'] = 'Joe'
student_dict['last_name'] = 'Rogan'
student_dict['gender'] = 'Male'
student_dict['age'] = 21
student_dict['marital_status'] = True
student_dict['skills'] = []
student_dict['country'] = 'China'
student_dict['city'] = 'Beijing'
student_dict['address'] = 'Tiammen Square'

student_dict['skills'].append('Boxing')
print(student_dict.keys())
print(student_dict.values())

print(student_dict.items())

del student_dict['skills']
print(student_dict)