# 1.
# name = input("Enter student name: ")
# file = open("students.txt", "w", encoding='UTF-8')
# file.write(name)
# file.close()


# 2.
# file = open("message.txt", "r")
# content = file.read()
# print(content)
# file.close()


# 3.
# file = open("subjects.txt", "r")
# line1 = file.readline()
# line2 = file.readline()                   
# print(line1, end="")
# print(line2, end="")
# file.close()


# 4.
# file = open("colors.txt", "r")
# lines = file.readlines()
# print(lines)
# file.close()

#5.
# name = input("Enter new student name: ")
# file = open("students.txt", "a")
# file.write(name + "\n")
# file.close()


#6.
# with open("notes.txt", "r") as file:
#     lines = file.readlines()
#     count = len(lines)
# print("Total lines:", count)


#7.
# with open("story.txt", "r") as file:
#     content = file.read()
#     words = content.split()
#     count = len(words)
# print("Total words:", count)


#8.
# with open("marks.txt", "r") as file:
#     marks = []
#     for line in file:
#         if line.strip() != "":
#             marks.append(int(line))
# total = sum(marks)
# average = total / len(marks)
# print("Total:", total)
# print("Average:", average)


#9.
# with open("source.txt", "r") as source:
#     content = source.read()
# with open("destination.txt", "w") as destination:
#     destination.write(content)


#10.
# with open("../data/marks.txt", "r") as file:
#     content = file.read()
#     print(content)


#11.
# with open("numbers.txt", "r") as file:
#     numbers = file.readlines()
# with open("even.txt", "w") as even:
#     with open("odd.txt", "w") as odd:
#         for line in numbers:
#             if line.strip() != "":
#                 num = int(line)
#                 if num % 2 == 0:
#                     even.write(str(num) + "\n")
#                 else:
#                     odd.write(str(num) + "\n")




# with open("numbers.txt", "r") as file:
#     numbers = file.readlines()

# with open("even.txt", "w") as even:
#     for line in numbers:
#             if line.strip() != "":
#                 num = int(line)
#                 if num % 2== 0:
#                     even.write(str(num) + "\n")
                

# with open("odd.txt", "w") as odd:
#     for line in numbers:
#         if line.strip() != "":
#             num = int(line)
#             if num % 2!= 0:
#                 odd.write(str(num) + "\n")
            

#12.
# with open("raw.txt", "r") as file:
#     lines = file.readlines()
# with open("clean.txt", "w") as file:
#     for line in lines:
#         if line.strip() != "":
#             file.write(line.strip() + "\n")


#13.
# search_word = input("Enter word to search: ")
# with open("message.txt", "r") as file:
#     content = file.read()
#     words = content.split()
#     count = 0
#     for word in words:
#         if word.lower() == search_word.lower():
#             count += 1
# print("Occurrences:", count)



#14.
# with open("marks.txt", "r") as file:
#     lines = file.readlines()
# with open("result.txt", "w") as file:
#     for line in lines:
#         if line.strip() != "":
#             print(lines)
#             name, mark = line.split()
#             mark = int(mark)
#             if mark >= 40:
#                 result = "Pass"
#             else:
#                 result = "Fail"
#             file.write(name + " " + result + "\n")



#15.
# message = input("Enter new message: ")
# with open("diary.txt", "r") as file:
#     content = file.read()
# with open("diary.txt", "a") as file:
#     if content != "" and not content.endswith("\n"):
#         file.write("\n")
#     file.write(message + "\n")

