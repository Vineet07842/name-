number = []
for i in range(5):
   num = int(input(f"enter the number{i+1} :"))
   number.append(num)
if(number[0]>number[1] and number[0]>number[2] and number[0]>[3] and number[0]>number[4]):
   print("Number 1st is greatest")
if(number[1]>number[0] and number[1]>number[2] and number[1]>number[3] and number[1]>number[4]):
   print("Number 2nd is greatest")
if(number[2]>number[0] and number[2]>number[1] and number[2]>number[3] and  number[2]>number[4]):
   print("Number 3rd is greatest")
if(number[3]>number[0] and number[3]>number[1] and number[3]>number[2] and number[3]>number[4]):
   print("Number 4th is greatest")            
if(number[4]>number[0] and number[4]>number[1] and number[4]>number[2] and number[4]>number[3]):
   print("Number 5th is greatest")