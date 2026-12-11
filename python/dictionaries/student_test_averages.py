"""

PROBLEM: 

Given a list of students and their scores across various tests ('name test_id:score ...'),
print the average score for each student, followed by the average score for each test.
Both outputs are sorted alphabetically.

EXAMPLE:

Sample Input:

4
jan a:4 b:3
artur d:2 a:7
karol c:3.5 a:4 d:4 b:5
sylwester eee:4

Sample Output:

artur 4.5
jan 3.5
karol 4.125
sylwester 4.0
a 5.0
b 4.0
c 3.5
d 3.0
eee 4.0

"""

def calculate_averages() -> None:
    n = int(input())
    students: dict[str, float] = {}
    tests: dict[str, list[float]] = {}

    for _ in range(n):
        # Replace colons with spaces to unpack student name and alternating test/score pairs
        student_name, *rest = input().replace(":", " ").split()
        
        total = 0.0
        count = len(rest) // 2

        # Step by 2 to process each (test_id, score) pair together
        for k in range(0, len(rest), 2):
            test_id = rest[k]
            score = float(rest[k + 1])

            total += score

            # Group scores by test_id to calculate test averages after reading all inputs
            if test_id not in tests:
                tests[test_id] = []
            tests[test_id].append(score)

        students[student_name] = total / count

    for student in sorted(students):
        print(student, students[student])

    for test in sorted(tests):
        average = sum(tests[test]) / len(tests[test])
        print(test, average)

if __name__ == "__main__":
    calculate_averages()
