import os
a = input()
if not os.path.exists(a):
    os.mkdir(a)
    print("Directory Created")
else:
    print("Directory Already Exists")
