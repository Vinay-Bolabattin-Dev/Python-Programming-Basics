#Conditional statements 
# price_per_bag=300
# quantity= (int(input("total bags= ")))
# total_price= price_per_bag*quantity 
# if quantity>=100:
#     discount=total_price*0.10 
#     new_amount= total_price - discount
#     print(f'final price (with 10% off)={new_amount}')
# elif quantity>=50:
#     discount=total_price*0.05 
#     new_amount= total_price - discount
#     print(f'final price (with 5% off)={new_amount}')
# else:
#     print(f"final amount( no discount): {total_price} ")

#-----------------------------------------------------------
# num=int(input('Enter a number: '))

# if num==0:
#     print("Zero (Even)")
# elif num>0:
#     if num % 2==0:
#         print("positive (Even)")
#     else:
#         print("Positive (Odd)")
# elif num <0 :
#     if num %2 ==0:
#         print("Negative (Even )")
#     else:
#         print("Negative (Odd)")
#-------------------------------------------

# diameter = input('Bar size (8mm/10mm/12mm): ').strip().lower()
# bundles=int(input("Bundles left: "))

# if diameter in("8" ,"8mm") and bundles < 2:
#     print ("Reorder 8mm steel imediately")
# elif diameter in ("10", "10mm","12", "12mm" ) and bundles < 3:
#     print("low stock of heavy bars - place order")
# else :
#     print("stock is ok")
#---------------------------------------

# marks = int(input("Enter your marks: "))

# if marks <0 or marks >100 :
#     print("Invalid marks ")
# elif marks >=75 :
#     print('Distincation ')
# elif marks >=65:
#     print ('First class ')
# elif marks>=40:
#     print ("pass") 
# else:
#     print("Fail")
##_-----------------------------------

# balance=5000
# new_balance= None

# amount=int(input("Enter withdrwal amount : "))
# if amount <=0 :
#     print("Invalid Amount")
# elif amount % 100 != 0:
#     print("Enter amount in multiples of 100")
# elif amount > balance :
#     print("Insuufficient balance  ")
# else :
#     new_balance= balance - amount 
#     print(f'Withdrawal successful. Remaining Balance: {new_balance}')
##--------------------------------------------------------------------

# a = int(input("Enter a:"))
# b = int(input("Enter b:"))
# c = int(input("Enter c:"))

# if a<=0 or b<=0 or c<=0 or (a+b<=c )or(a+c<=b) or (b+c<=a):
#     print("Not a valid triangle")
# elif a==b==c:
#     print('Equilateral Triangle')
# elif  a==b or b==c or a==c :
#     print("Issoceles triangle")
# else:
#     print("Scalene triangle")

""" Looping statements """
