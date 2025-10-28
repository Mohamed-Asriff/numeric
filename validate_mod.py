#validate_mod.py
import sys
def validate_data(num1,num2,num3):
    if all (10<= num <= 99 for num in (num1,num2,num3)):
        return num1,num2,num3
    else:
        print("invalid input-quitting....")
        sys.exit()
