def calc_total(char):
    if len(char) == 0:
        return 0
    else:
        return 1 + calc_total(char[1::])
    

    
char = str(input("Enter a string: "))
print(calc_total(char))