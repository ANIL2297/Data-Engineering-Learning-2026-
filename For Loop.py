#Expense = [1222,233,3434,2321,5656]
#total = 0
#for item in Expense:
#    total = total+item
#print(total)

#for i in range(1,11,):
 #   print(i+2)

Expense = [1222,233,3434,2321,5656]
total  = 0
for i in range(len(Expense)):
    print("Month: ", (i+1), "Expense",Expense[i])
    total = total + Expense[i]
    print("Total Expense: ", total)
