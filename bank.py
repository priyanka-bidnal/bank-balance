import sys
if len(sys.argv) == 3:
    balance = float(sys.argv[1])
    deposit= float(sys.argv[2])
else:
    balance = 1000.0      
    deposit = 500.0       
updated= balance + deposit
print("Initial Balance:", balance)
print("Deposit Amount:", deposit)
print("Updated Balance:", updated)
