print('''welcome to haunted castle
your mission is to stay alive till sunrise''')
direction = input("you have stairs in-front of you, what will you do? go up or stay down: ").lower()

if direction == "go up" or "up":
    print("you climbed the stairs and you see 3 doors in front of you.")
    doors = input(
        "you are in-front of the 3 doors, which door would you like to open? "
        "black door, red door, or purple door: ").lower()
    if doors == "black door":
        print('''you opened the black door.
        A horde of bats flied towards you and ate you
        YOU ARE DEAD''')
    elif doors == "red door":
        print('''you opened red door and went inside.
        All you see is dead bodies and lot's of blood.
        you suddenly see a shiny light''')
        keys = input("you see keys in the blood, will you pick up? "
                     "Y or N ").lower()
        if keys == "y":
            print('''you picked the keys and came out of the room.
            you went downstairs used the key to open to door to escape haunted castle
            YOU ARE SAVED''')
        else:
            print('''you did not pick up the keys and turn back towards the door
            as you see the door, the dead bodies around you wake up and KILL YOU
            YOU ARE DEAD''')
    elif doors == "purple door":
        print('''you opened purple door.
        You entered the room and the door closed as you went inside
        The floor collapsed and you fell in a pit full of snakes
        YOU ARE DEAD''')
else:
    print("you are dead, chandler fell on you")





