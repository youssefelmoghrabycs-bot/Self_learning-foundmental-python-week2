#factor used to Recursion
# def factor_number(n):
#     if n==1:
#         return 1
#     else:
#      return n*factor_number(n-1)





# print(factor_number(5))    



# ودا مثال لتأكيد الفهم المثال دا بيحسب مجموعه الارقام من 1ل
#n
def  sum_to_n(n):
    if n==1:
        return 1
    else:
        return n+sum_to_n(n-1)


print (sum_to_n(4))



