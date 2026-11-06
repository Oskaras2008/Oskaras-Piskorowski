def sum_digit(numb):
    
    if len(numb) == 0:
        return 0
    else:
        return int(numb[0]) + sum_digit(numb[1::])
    
    

numb = input("Enter a number")
print(sum_digit(numb))