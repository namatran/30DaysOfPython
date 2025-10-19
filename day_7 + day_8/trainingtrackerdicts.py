# Training Session Logger with Stats

# Store each training session as a dict with: date, art (bjj/muay thai/etc), duration, techniques practiced, notes
# Keep all sessions in a list
# Calculate stats: total hours trained, most practiced art, average session length
# Display all sessions in a readable format

training_log = []

while True:
    addsesh = input('Add a session? (yes)')
    if addsesh == 'yes':
        session = {}
        userinput = input('Put comma between. Enter date,art,duration,techniques practiced (tech1/tech2/tech3): ')
        parts = userinput.split(",")  # Now parts is a list
        session['date'] = parts[0]
        session['art'] = parts[1]
        session['duration'] = float(parts[2])
        session['techniques'] = parts[3].split('/')
        training_log.append(session)
    else:
        break

print("\n=== Training Log ===")
for session in training_log:
    print(session)
    