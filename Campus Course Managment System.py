#---------------------------- Campus Course Management System ----------------------------
#---------------------- Name: Aaryan | Enrolment No.: 2502140002 -------------------------
#Command Example: ADD S1 CS101
#Command Example: DROP S1 CS101

#For Password Protection
while True:
    password = input("Enter the password: ")
    if password == "Aaryan9907":
        print("✅ Access Granted.")
        break
    else:
        print("❌ Incorrect! Try Again.")

courses = {
    'CS101': {'cap': 2, 'prereq': set(), 'enrolled': set(), 'wait': []},
    'CS102': {'cap': 2, 'prereq': {'CS101'}, 'enrolled': set(), 'wait': []}
}

students = {
    'S1': {'done': set()},
    'S2': {'done': {'CS101'}},
    'S3': {'done': {'CS101'}}
}

def add_course(student_id, course_id):
    course = courses[course_id]
    student = students[student_id]

    if not course['prereq'].issubset(student['done']):
        print(f"❌ {student_id} missing prerequisites for {course_id}.")
        return

    if student_id in course['enrolled']:
        print(f"⚠️ {student_id} already enrolled in {course_id}.")
        return

    if len(course['enrolled']) < course['cap']:
        course['enrolled'].add(student_id)
        print(f"✅ Enroll {student_id} -> {course_id} OK (cap left {course['cap'] - len(course['enrolled'])})")
    else:
        course['wait'].append(student_id)
        print(f"🕒 {course_id} full — {student_id} added to waitlist.")
    pass


def drop_course(student_id, course_id):
    course = courses[course_id]

    if student_id in course['enrolled']:
        course['enrolled'].remove(student_id)
        print(f"❎ {student_id} dropped {course_id}")

        if course['wait']:
            next_student = course['wait'].pop(0)
            course['enrolled'].add(next_student)
            print(f"➡️  {next_student} moved from waitlist to enrolled in {course_id}.")

    elif student_id in course['wait']:
        course['wait'].remove(student_id)
        print(f"❎ {student_id} removed from waitlist of {course_id}.")
    else:
        print(f"⚠️ {student_id} not found in {course_id}.")
    pass


def generate_report():
    print("\n📊 REPORT")
    for cid, data in courses.items():
        print(f"{cid}: Enrolled={data['enrolled']} | Waitlist={data['wait']}.")
    print("----------------------------")
    pass

print("------- Campus Course Registration System --------")
print("Commands: ADD <student> <course> | DROP <student> <course> | REPORT | EXIT")

while True:
    cmd = input("\nEnter command: ").strip().upper()
    if cmd == "EXIT":
        print("👋🏻 Goodbye!")
        break
    elif cmd == "REPORT":
        generate_report()
    else:
        parts = cmd.split()
        if len(parts) == 3:
            action, sid, cid = parts
            if action == "ADD":
                add_course(sid, cid)
            elif action == "DROP":
                drop_course(sid, cid)
            else:
                print("⚠️ Invalid command.")
        else:
            print("⚠️ Invalid input format.")
