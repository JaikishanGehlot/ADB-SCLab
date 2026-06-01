from concurrent.futures import ThreadPoolExecutor

students = [
    (1, "Ram"),
    (2, "Shyam"),
    (3, "Ravi")
]

marks = [
    (1, 85),
    (2, 90),
    (3, 78)
]

def join_record(student):
    for mark in marks:
        if student[0] == mark[0]:
            return (student[0], student[1], mark[1])

with ThreadPoolExecutor() as executor:
    result = list(executor.map(join_record, students))

print("Joined Table:")
for row in result:
    print(row)