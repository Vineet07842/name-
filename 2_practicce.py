result = []
for i in range(3):
    marks = int(input(f"enter the marks {i+1} :"))
    result.append(marks)

total_percentage = sum(result)/300*100
if(total_percentage>=40 and result[0]>33 and result[1]>33 and result[2]>33):
    print("You are pass",total_percentage)
else:
    print("You are fail",total_percentage)   
        