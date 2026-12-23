# 9) Accept marks for five subjects and calculate total, average, and grade.

def grade(n):
    g = 0;
    if n<33:
         g=0
    elif n < 40:
        g=1
    elif n < 50:
        g=2
    elif n < 60:
        g=3
    elif n < 70:
        g=3.5
    elif n < 80:
        g=4
    elif n>79:
        g=5
    return g

c = 0
sub = []

while c < 5:
    c += 1
    score = float(input(f"Enter Subject {c} score: "))
    sub.append(score)

total = sum(sub)
avg = total / 5
grd = (grade(sub[0]) + grade(sub[1]) + grade(sub[2]) + grade(sub[3]) + grade(sub[4])) / 5
print(f"Sum: {total} | Average: {avg} | GPA: {grd}")
