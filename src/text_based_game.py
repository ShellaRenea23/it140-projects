# Author: Shelby Williams
# Cyber-Heist: Mainframe Meltdown - Text-Based Adventure Game


def show_instructions():
    """Print the game title, objective, and valid player commands."""
    print("Cyber-Heist: Mainframe Meltdown")
    print("Collect all 6 tools inside OmniCorp Tower before confronting Director Vance.")
    print("Move commands: go north, go south, go east, go west")
    print("Add to Inventory: get <item name>")
    print("--------------------------------------------------")


def show_status(current_room, inventory, rooms):
    """Display the player's current room, inventory, and any visible item."""
    print(f"\nYou are in the {current_room}")
    print(f"Inventory: {inventory}")

    # Show the item in the room if one exists and has not been collected yet
    room_item = rooms[current_room].get("item")
    if room_item and room_item not in inventory:
        print(f"You see a {room_item}")

    print("----------------------")


def main():
    """Run the main gameplay loop for Cyber-Heist: Mainframe Meltdown."""
    # Map of OmniCorp Tower rooms, directional exits, and collectable items.
    # Lobby (start) and Command Center (villain) contain no collectable items.
    rooms = {
        "Lobby": {
            "north": "Security Office",
            "east": "Server Room",
        },
        "Security Office": {
            "south": "Lobby",
            "east": "R&D Lab",
            "item": "Keycard",
        },
        "Server Room": {
            "west": "Lobby",
            "north": "R&D Lab",
            "east": "Maintenance Bay",
            "item": "Decryptor",
        },
        "R&D Lab": {
            "west": "Security Office",
            "south": "Server Room",
            "east": "Executive Lounge",
            "item": "EMP Grenade",
        },
        "Maintenance Bay": {
            "west": "Server Room",
            "north": "Executive Lounge",
            "item": "Plasma Torch",
        },
        "Executive Lounge": {
            "west": "R&D Lab",
            "south": "Maintenance Bay",
            "east": "Vault Antechamber",
            "item": "Biometric Spoofer",
        },
        "Vault Antechamber": {
            "west": "Executive Lounge",
            "north": "Command Center",
            "item": "Admin Override Chip",
        },
        "Command Center": {
            "south": "Vault Antechamber",
        },
    }

    villain_room = "Command Center"
    total_items = 6
    current_room = "Lobby"
    inventory = []

    show_instructions()

    while True:
        show_status(current_room, inventory, rooms)

        raw_command = input("Enter your move: ").strip()
        if not raw_command:
            print("Invalid command. Try 'go <direction>' or 'get <item name>'.")
            continue

        parts = raw_command.split(maxsplit=1)
        action = parts[0].lower()

        if len(parts) < 2:
            print("Invalid command. Include a direction or item name.")
            continue

        target = parts[1].strip()

        if action == "go":
            direction = target.lower()
            if direction in ("north", "south", "east", "west"):
                if direction in rooms[current_room]:
                    current_room = rooms[current_room][direction]
                else:
                    print("You can't go that way!")
            else:
                print("Invalid direction. Use north, south, east, or west.")

        elif action == "get":
            room_item = rooms[current_room].get("item")
            if room_item and room_item not in inventory and target.lower() == room_item.lower():
                inventory.append(room_item)
                print(f"{room_item} retrieved!")
            elif room_item and room_item in inventory and target.lower() == room_item.lower():
                print(f"You already collected the {room_item}.")
            else:
                print(f"Can't get {target}!")

        else:
            print("Invalid command. Use 'go <direction>' or 'get <item name>'.")

        # Check win condition: all 6 items collected
        if len(inventory) == total_items:
            print(
                "\nCongratulations! You collected all 6 items and bypassed "
                "Director Vance's mainframe defenses!"
            )
            print("Thanks for playing the game. Hope you enjoyed it.")
            break

        # Check lose condition: entering Director Vance's room before collecting all items
        if current_room == villain_room:
            print(
                "\nACCESS DENIED... Director Vance locked down OmniCorp Tower! GAME OVER!"
            )
            print("Thanks for playing the game. Hope you enjoyed it.")
            break


if __name__ == "__main__":
    main()
