a = 2
if a == 2:
    print("two")
else:
    print("not two")

# hamne jo code likha ushme hamne condition he ki ager value 2 hoga then two print krega 
# else wo hame not two return krega but ager koi user bole mujhe ye condtion baar baar run krke btao
# like 1000 baar to kya hum 1000 baar run krne baithenge ye hamare liye costly and cheap wayhoga and time consuming hoga
# to isliye ham loop ka use karte he jisse ham baar baar code run kar sakte he bina baar baar likhne ke
# loop ke 3 type hote he for loop while loop do while loop


# for loop ka use ham tab karte he jab hame pata hota he ki hame kitni baar code run karna he
# while loop ka use ham tab karte he jab hame nahi pata hota he ki hame kitni baar code run karna he
# do while loop ka use ham tab karte he jab hame kam se kam ek baar code run karna he chahe condition true ho ya false ho

# for loop ka syntax hota he

# for variable in sequence:
#     # code to be executed

# example
# print number from 1 to 5
for i in range(1,6):
    print(i, end = " ")
    # print(i)

# range() function ka use ham tab karte he jab hame ek sequence of numbers generate karna he
# range() function ke 3 parameters hote he start, stop, step
# start parameter ka default value 0 hota he
# stop parameter ka default value 0 hota he
# step parameter ka default value 1 hota he
# range() function ke 3 parameters hote he start, stop, step
# example
# print number from 0 to 9
for i in range(10):
    print(i, end = " ")
    # print(i)

# print number from 1 to 10 with step 2
for i in range(1,11,2):
    print(i, end = " ")
    # print(i)

# print number from 10 to 1
for i in range(10,0,-1):
    print(i, end = " ")
    # print(i)

# print number from 1 to 10 with step 3
for i in range(1,11,3):
    print(i, end = " ")
    # print(i)

# print number from 10 to 1 with step 2
for i in range(10,0,-2):
    print(i, end = " ")
    # print(i)

# print number from 1 to 100
for i in range(1,101):
    print(i, end = " ")
    # print(i)

# while loop ka syntax hota he
# while condition:
#     # code to be executed
# example
a = 1
while a <= 5:
    print(a, end = " ")
    a += 1
    # print(a)

# print number from 1 to 10
a = 1
while a <= 10:
    print(a, end = " ")
    a += 1
    # print(a)

# print number from 10 to 1
a = 10
while a >= 1:
    print(a, end = " ")
    a -= 1
    # print(a)

# print number from 1 to 100
a = 1
while a <= 100:
    print(a, end = " ")
    a += 1
    # print(a)

# print number from 1 to 10 with step 2
a = 1
while a <= 10:
    print(a, end = " ")
    a += 2
    # print(a)

# print number from 10 to 1 with step 2
a = 10
while a >= 1:
    print(a, end = " ")
    a -= 2
    # print(a)

# do while loop ka syntax hota he
# do:
#     # code to be executed
# while condition;
# example

a = 1
while True:
    print(a, end = " ")
    a += 1
    if a > 5:
        break
    # print(a)

# print number from 1 to 10
a = 1
while True:
    print(a, end = " ")
    a += 1
    if a > 10:
        break
    # print(a)

# print number from 10 to 1
a = 10
while True:
    print(a, end = " ")
    a -= 1
    if a < 1:
        break
    # print(a)

# print number from 1 to 100
a = 1
while True:
    print(a, end = " ")
    a += 1
    if a > 100:
        break
    # print(a)

# print number from 1 to 10 with step 2
a = 1
while True:
    print(a, end = " ")
    a += 2
    if a > 10:
        break
    # print(a)

# print number from 10 to 1 with step 2
a = 10
while True:
    print(a, end = " ")
    a -= 2
    if a < 1:
        break
    # print(a)

#disadvantage of loop
# 1. infinite loop: agar hamne loop ke condition ko galat likha to hamara loop infinite loop ban jayega aur hamara program crash ho jayega
# 2. time consuming: agar hamne loop ke condition ko galat likha to
# hamara loop infinite loop ban jayega aur hamara program crash ho jayega
# 3. memory consuming: agar hamne loop ke condition ko galat likha to
# hamara loop infinite loop ban jayega aur hamara program crash ho jayega

# example of infinite loop
# while True:
#     print("infinite loop")

# example of time consuming loop
# a = 1
# while a > 0:
#     print(a, end = " ")
#     a += 1

# example of memory consuming loop
# a = 1
# while a > 0:
#     print(a, end = " ")
#     a += 1

# ye kaise memory consume kr rha time consume kr rha he ye apka question he 
# answer is ki jab ham infinite loop me hote he to hamara program continuously run hota he aur hamara computer ke resources consume karta he jaise ki CPU, RAM, etc. 
# aur jab hamara program continuously run hota he to hamara computer slow ho jata he aur eventually crash ho jata he. isliye infinite loop ko avoid karna chahiye.
