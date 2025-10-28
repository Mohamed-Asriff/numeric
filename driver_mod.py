#driver_mod.py
from input_mod import input_data
from validate_mod import validate_data
from max_mod import find_max
from display_mod import disp_maximum

def main():
    num1,num2,num3=input_data()
    num1,num2,num3=validate_data(num1,num2,num3)
    max_num=find_max(num1,num2,num3)
    disp_maximum(max_num)

if __name__=="__main__":
    main()
