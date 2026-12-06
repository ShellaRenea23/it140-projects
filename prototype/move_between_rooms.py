
# Developer: Shelby Williams
# IT-140 Module Six Milestone
# Cyber-Heist: Mainframe Meltdown

# Dictionary linking the rooms inside OmniCorp Tower
rooms = {
    'Lobby': {'north': 'Security Checkpoint'},
    'Security Checkpoint': {
        'south': 'Lobby',
        'east': 'Server Room'
    },
    'Server Room': {
        'west': 'Security Checkpoint',
        'north': 'R&D Lab',
        'east': 'Maintenance Shaft',
        'south': 'Executive Lounge'
    },
    'R&D Lab': {'south': 'Server Room'},
    'Maintenance Shaft': {'west': 'Server Room'},
    'Executive Lounge': {
        'north': 'Server Room',
        'south': 'Armory'
    },
    'Armory': {
        'north': 'Executive Lounge',
        'east': 'Command Center'
    },
    'Command Center': {'west': 'Armory'}
}

# Set the starting room
current_room = 'Lobby'

# Display the game title and instructions
print("Cyber-Heist: Mainframe Meltdown")
print("Welcome to OmniCorp Tower!")
print("Explore the building by moving between rooms.")
print("Move commands: go north, go south, go east, go west")
print("Enter 'exit' to end the game.")

# Main gameplay loop
while current_room != 'exit':

    # Display the player's current location
    print("\n------------------------------")
    print("You are in the", current_room)

    # Prompt the player for a command
    command = input("Enter your move: ").strip().lower()

    # Exit the game when requested
    if command == 'exit':
        current_room = 'exit'

    # Process movement commands
    elif command.startswith('go '):
        direction = command[3:].strip()

        # Validate the direction
        if direction not in ['north', 'south', 'east', 'west']:
            print("Invalid direction. Enter north, south, east, or west.")

        # Move the player if the room is connected
        elif direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
            print("You moved", direction, "into the", current_room)

        # Handle unavailable directions
        else:
            print("You can't go that way!")

    # Handle invalid commands
    else:
        print("Invalid command. Please enter a direction or 'exit'.")

# Display a closing message
print("\nThank you for playing Cyber-Heist: Mainframe Meltdown!")
