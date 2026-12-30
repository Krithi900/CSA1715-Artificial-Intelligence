room = {'A': 'Dirty', 'B': 'Dirty'}
position = 'A'

while 'Dirty' in room.values():
    print("Vacuum is in Room", position)

    if room[position] == 'Dirty':
        print("Cleaning Room", position)
        room[position] = 'Clean'

    if position == 'A':
        position = 'B'
    else:
        position = 'A'

print("Both rooms are clean")
print(room)
