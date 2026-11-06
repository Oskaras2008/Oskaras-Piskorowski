def sum_list(numb):
    count = 0
    if len(numb) == 0:
        return 0
    else:
        
        return numb[0] + sum_list(numb[1::])

    
numb = eval(input("Enter a list of numbers: "))
print(sum_list(numb))