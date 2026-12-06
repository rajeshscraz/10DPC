task = ["eat", "tea", "tan", "ate", "nat", "bat"]
print(task)

task.sort()
task.append("cat")
print(task)

for i in task:
    print(i)
    if i == "tan":
        print("Found tan!")

task.reverse()
print(task)

task.remove("bat")
print(task)