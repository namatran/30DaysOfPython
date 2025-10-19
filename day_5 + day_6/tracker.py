# Stores your last 5-7 activities in a list (for one spike area, keep it simple)
# Lets you add new activities
# Shows you all your recent activities
# Calculates total hours

volunteeringlog = []
totalHours = 0

while True:
    activity = input('Activity: ')
    hours = float(input('How many hours: '))
    volunteeringlog.append([activity,hours])
    if input('End?: [yes])') == 'yes':
        break

print('\n=== Volunteering Log ===')
for i in volunteeringlog:
    print(print(f"{i[0]}: {i[1]} hours"))
    totalHours += i[1]

print('Total Hours: ', totalHours)