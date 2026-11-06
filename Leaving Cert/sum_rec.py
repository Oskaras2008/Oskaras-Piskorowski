def sum_rec(numb):

    if numb  == 1:
        return 1
    else:
        return (numb**-1) + sum_rec(numb-1)
    

numb = int(input("Enter a number"))
print(sum_rec(numb))