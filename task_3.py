schedule = {
    ("Monday", "08:30"): {"subject": "Python", "type": "лекція"},
    ("Monday", "10:15"): {"subject": "Python", "type": "лр"},
    ("Wednesday", "12:00"): {"subject": "English", "type": "пз"},
}


def show_schedule():
    for (day, time), info in schedule.items():
        print(f"{day} {time} -> {info['subject']} ({info['type']})")


def add_or_edit_class(day, time, subject, lesson_type):
    schedule[(day, time)] = {"subject": subject, "type": lesson_type}


def delete_class(day, time):
    if (day, time) in schedule:
        del schedule[(day, time)]
    else:
        print("Slot not found")


show_schedule()

while True:
    print("\n1-show, 2-add/edit, 3-delete, 0-exit")
    cmd = input().strip()
    if cmd == "0":
        break
    elif cmd == "1":
        show_schedule()
    elif cmd == "2":
        d = input("day: ").strip()
        t = input("time: ").strip()
        subj = input("subject: ").strip()
        ltype = input("type (лекція/лр/пз): ").strip()
        add_or_edit_class(d, t, subj, ltype)
    elif cmd == "3":
        d = input("day: ").strip()
        t = input("time: ").strip()
        delete_class(d, t)
