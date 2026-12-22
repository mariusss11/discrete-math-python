# Problem 1: Courses (no libraries)
# Minimum number of semesters to finish all courses, or -1 if there is a cycle.

# n = no. of courses
# r = no. of relations
# n r
# 3 2
# 1 3
# 2 3

n, m = input("Courses, relations: ").split()
n = int(n)
m = int(m)

relations = []
for _ in range(m):
    prev_course, next_course = input("Prerequisite course: ").split()
    relations.append((int(prev_course), int(next_course)))

remaining = set(range(1, n + 1))
semesters = 0

while remaining:
    # A course is blocked if any of its prerequisites is still not taken
    blocked = set()
    for prev_course, next_course in relations:
        if prev_course in remaining:
            blocked.add(next_course)

    # Courses we can take in this semester
    can_take = remaining - blocked

    # If no course can be taken, there is a cycle
    if not can_take:
        semesters = -1
        break

    remaining -= can_take
    semesters += 1

print(semesters)
