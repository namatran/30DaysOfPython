# Option 1: Discord Command Parser (most relevant)

# Build a simple command handler that takes input like "!ai ask what is python"
# Parse it into: command = "ai", action = "ask", prompt = "what is python"
# Use: .split(), .strip(), .lower(), slicing
# Why it matters: This is literally what you'll need for the Discord bot

command = input("Please enter a command !ai [prompt]: ")

command = command.strip()

parts = command.split(" ")
if len(parts) < 3:
    print("Invalid command format")
elif str(parts[0]) != '!ai':
    print('Invalid prompt')
elif str(parts[1]) != 'ask':
    print('Invalid action')
else:
    command = parts[0]
    action = parts[1]
    message = " ".join(parts[2:])

    print(command)
    print(action)   
    print(message)  