U = int(input(" Please enter Number of Units you Consumed : "))
if(U < 50):
    A = U * 2.60
    S=25
elif(U <= 100):
    A = 130 + ((U - 50) * 3.25)
    S = 35
elif(U <= 100):
    A = 130 + ((U - 50) * 3.25)
    S = 35
else:
    A = 130 + 162.50 + 526 + ((U - 200) * 8.45)
    S = 75
T = A + S
print("\nYOUR ELECTRICITY BILL = %.2f" %T)