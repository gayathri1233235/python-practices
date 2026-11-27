#1 
a = 25
b = 25.0
c = "25"
d = True
print(type(a))
print(type(b))
print(type(c))
print(type(d))

#2 
a = 10+5j
print(type(a))
print(a.real)
print(a.imag)

#3 
a = False
b = "false"
print(type(a))
print(type(b))

#4 
a = 10
print(type(a))
b = "Ten"
print(type(b))

# Topic 2 
#5 
student1 = 75
student2 = 60
print(student1 == student2)

# 6
file1 = 8 
file2 = 5 
print(file1!=file2)

#7
ravi = 20
anita = 22
print(ravi<anita)
print(anita>ravi)

#8
scored = 40
pass_mark = 40
print(scored>=pass_mark)

#9
bag_weighs = 15
limit = 15
print(bag_weighs<=limit)

# topic 3 
# Raju, Ram, Krishna, Arun, 
# 10
names = ["Raju", "Ram", "Krishna", "Arun"]
print(names)

#11
names = ["Raju", "Ram", "Krishna", "Arun"]
print(names[2])
print(names)
#12
print(names[-2])
#13
print(names[:3])
print(names[-2:])
#14
print(len(names))
a = names[0]
b = names[:1]
print(a)
print(b)
print(type(a))
print(type(b))

#Day 3
#topic 1
#15
a = "python"
print(a[0])
print(a[-1])
print(type(a))
#16
print(a[1:4])
#17
first_name = "Raju"
last_name = "Kumar"
full_name = first_name + " " + last_name
print(full_name)

#18
name = "Raju Kumer"
new_name = name.replace("kumer", "Kumar")
print(name)
print(new_name)
#19
text = "red red blue"
new_text = text.replace("red", "green")
print(text)
print(new_text)

#20 topic 2
names = ["raju","ram"]
names.append("anita")
print(names)
#21
names = ["raju","ram","arun"]
names.insert(1,"anita")
print(names)

#22
names = ["Raju", "Ram"]
names.extend(["Anita", "Arun"])
print(names)

#23

names = ["Ram", "Anita", "Ram", "Arun"]
print(names.index("Ram"))
print(names.count("Ram"))
#24
marks = [70, 85, 90, 75]

print(marks[1])
print(marks[:2])
print(len(marks))
#25

names = ["Raju", "Ram", "Anita"]
names[1] = "Ramesh"
print(names)
print(len(names))
# 26
marks = [80, 65, 90, 75]
marks.sort()
print(marks)
#27
marks.reverse()
print(marks)
#28
names = ["Ram", "Anita", "Ram", "Arun"]
names.remove("Ram")
print(names)
#29
names = ["Raju", "Ram", "Anita"]
removed = names.pop(1)
print(removed)
print(names)
#30
names = ["Raju", "Ram", "Anita"]
removed = names.pop()
print(removed)
print(names)
#31
names = ["Raju", "Ram", "Anita", "Arun"]
del names[:2]
print(names)
#32

names = ["Raju", "Ram", "Anita"]
names.clear()
print(names)
print(len(names))
#33
resolution = (1920, 1080)
print(type(resolution))
print(resolution[0])
print(resolution[-1])
print(len(resolution))
#34
scores = (80, 90, 80, 75)
print(scores[-2:])
#35
scores = (80, 90, 80, 75)
print(scores.count(80))
print(scores.index(80))
#36
score = (80,)
print(score)
print(type(score))
#37
scores = (70, 85, 90)
new_scores = (75,) + scores[1:]
print(scores)
print(new_scores)
