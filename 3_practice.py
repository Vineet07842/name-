p1 = "robin gandu"
p2 =  "deepak gandu"
p3 = "vikas gandu"
p4 = "uday gandu"

comments = input("enter your comment :")
if((p1 in comments) or (p2 in comments) or (p3 in comments) or (p4 in comments) ):
    print("spam alert")
else:
    print("not a spam")
