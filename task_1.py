ROOM_COUNT = 3

groups = {
    "KN-11": ["Ivanenko", "Petrenko", "Koval"],
    "KN-12": ["Bondar", "Shevchenko", "Tkachenko"],
}

rooms = {
    101: {"students": ["Ivanenko", "Bondar"], "max_capacity": 2},
    102: {"students": ["Petrenko"], "max_capacity": 2},
    103: {"students": ["Koval", "Shevchenko", "Tkachenko"], "max_capacity": 4},
}


def show_all():
    for g_name, members in groups.items():
        print(f"Group {g_name}: {members}")
    for r_num, info in rooms.items():
        cur_cnt = len(info["students"])
        print(
            f"Room {r_num}: {info['students']} "
            f"(current={cur_cnt}, max={info['max_capacity']})"
        )


def move_student_group(surname, from_group, to_group):
    if from_group not in groups or to_group not in groups:
        print("Invalid group")
        return
    if surname not in groups[from_group]:
        print("Student not found in source group")
        return
    if surname in groups[to_group]:
        print("Student already in target group")
        return
    groups[from_group].remove(surname)
    groups[to_group].append(surname)


def move_student_room(surname, from_room, to_room):
    if from_room not in rooms or to_room not in rooms:
        print("Invalid room")
        return
    if surname not in rooms[from_room]["students"]:
        print("Student not found in source room")
        return
    target = rooms[to_room]
    if len(target["students"]) >= target["max_capacity"]:
        print("Target room is full")
        return
    rooms[from_room]["students"].remove(surname)
    target["students"].append(surname)


def find_student(surname):
    found_groups = [g for g, members in groups.items() if surname in members]
    found_rooms = [r for r, info in rooms.items() if surname in info["students"]]
    print(f"Student {surname}: groups={found_groups}, rooms={found_rooms}")


show_all()

while True:
    print("\n1-show, 2-move group, 3-move room, 4-find, 0-exit")
    cmd = input().strip()
    if cmd == "0":
        break
    elif cmd == "1":
        show_all()
    elif cmd == "2":
        s = input("surname: ").strip()
        g1 = input("from group: ").strip()
        g2 = input("to group: ").strip()
        move_student_group(s, g1, g2)
    elif cmd == "3":
        s = input("surname: ").strip()
        r1 = int(input("from room: ").strip())
        r2 = int(input("to room: ").strip())
        move_student_room(s, r1, r2)
    elif cmd == "4":
        s = input("surname: ").strip()
        find_student(s)

