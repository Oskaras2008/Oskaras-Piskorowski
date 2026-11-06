def sum_odd(numb):

    if numb <= 1:
        return 0
    
    if numb % 2 == 0:
        return sum_odd(numb - 1)
    
    return numb - 2 +sum_odd(numb - 2 )
    

numb = int(input("Enter a number"))
print(sum_odd(numb))
