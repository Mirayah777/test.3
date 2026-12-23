students = {

"Aarav": 85,

"Diya": 92,

"Rohan": 78,

"Meera": 95,

"Kabir": 68

}

print(students)

total = 0

for score in students.values():
    total = total + score
average = total/len(students)

print("class average: ",average)

print("highest score: ",max(students.values()))

print("lowest score: ",min(students.values()))

name = input("enter student name: ").capitalize()

score = students.get(name)

print("student score ",score)
