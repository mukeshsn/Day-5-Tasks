import os
a=input()
if os.path.exists(a):
    print("Directory Exists")
else:
    print("Directory Does Not Exist")
