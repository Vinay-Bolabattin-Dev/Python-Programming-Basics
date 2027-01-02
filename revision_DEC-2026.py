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

# day=1
# while day <=7:
#     print(f"Water curing - Day {day}")
#     day +=1
##-------------------------------

# bags_in_stock=100
# while bags_in_stock >=15:
#     print(f"Bags remaining : {bags_in_stock}")
#     bags_in_stock -=15

# print('Time to reorder bags')

##-------------------------------------
"""PIN example """
# correct_pin = "1234"
# entered_pin = ""

# while entered_pin != correct_pin:
#     entered_pin=input("Enter site gate PIN: ").strip()

# print("Access Granted")
##---------------------------------------

# secert =7
# guess=0

# while guess !=secert:
#     guess=int(input('Enter a secret number (1-10): '))
#     if guess!=secert:
#         print('Wrong, try agian !')    

# print("Yau got ittt !!!! ")
##-------------------------------------------
# workers=[6,8,5]
# i=0
# while i<len(workers):
#     print(workers[i])
#     i+=1
##----------------------------

"""FOR loops """
# daily_workers=[6,8,5,9,7]
# total=0
# for workers in daily_workers:
#     total += workers
    
#     print(f"total workerrs days: - {total}")

##---------------------------------------------

# daily_workers = [6,8,5,9,7] 
# peak_count=0
# for workers in daily_workers:
#     if workers > 7:
#         print(f"Peak day: {workers} workers")
#         peak_count+=1
        
    
# print(f"Total peak days: {peak_count}")
##---------------------------------------------
# orders=[25,60,120,40,85,15]
# bulk_orders=[]

# for bags in orders:
#     if bags>=50:
#         bulk_orders.append(bags)

# print(f"Bulk order : {bulk_orders}")
##-----------------------------------------------

# daily_workers=[6,8,5,9,7]
# highest =daily_workers[0]

# for workers in daily_workers:
#     if workers>highest:
#         highest=workers

# print (f"Highest worker count: {highest}")
##----------------------------------------------

# mixer_loads = [4, 7, 3, 8, 6, 2, 7]

# full_loads=[]
# total_m3=0
# biggest_load= mixer_loads[0]

# for load in mixer_loads:

#     total_m3 += load
#     if load >=6:
#         full_loads.append(load)
#     if load > biggest_load:
#         biggest_load=load
    

# print(f"Full load: {full_loads}")
# print(f"total concrete pured: {total_m3} m3")
# print(f"Biggest single load: {biggest_load} m3")
## ------------------------------------------------------


# guess=" "

# while guess !='Done':
#     guess= input("curing done or not (type done): ").strip()
#     if guess !="Done":
#         print("Keep going curing is not done Yet")

# print("Morning curing is done")  

# log_code=""

# while log_code!="1412":
#     log_code= (input("Enter a log code (1412): ")).strip()
#     if log_code != " 1412":
#         print("Wrong slab log code ! please enter agian: ")

# print("Log code is correct ")


   
# curing_liters = [180, 220, 150, 260, 190, 240, 175]

# heavy_sessions=[]
# total_liters=0
# highest_session=curing_liters[0]
# heavy_count=0

# for litters in curing_liters:
#     total_liters +=litters
#     if litters>=200:
#         heavy_sessions.append(litters)
#         heavy_count +=1
#     if litters >highest_session:
#         highest_session=litters

# print(f" Heavy sessions(>=200L): {heavy_sessions}")
# print(f"Heavy session count: {heavy_count}")
# print(f"total water count: {total_liters}")
# print(f"Highest single session : {highest_session}")
##----------------------------------------------------------

# temps = [32, 29, 34, 28, 31, 27, 33]

# cool_days = []
# total_temp=0
# lowest_temp =temps[0]
# cool_count=0

# for temp in temps:
#     total_temp+=temp
#     if temp <=30:
#         cool_days.append(temp)
#         cool_count +=1
#     if temp <lowest_temp:
#         lowest_temp=temp


# avg_temp = total_temp / len(temps)

# print(f"Cool days (<= 30 C): {cool_days}")
# print(f"Cool day count: {cool_count}")
# print(f"Average temperature: {avg_temp:.2f} C")
# print(f"Lowest temperature: {lowest_temp} C")
##--------------------------------------------------
"""String
>immutable
>data stored in side quetos ( ''/ ""  ) """

# row_log="Morning, Afternoon, Evening "

# clean_log= row_log.strip().lower()

# print(clean_log)

# split_log=row_log.split(",")

# print(split_log)

# clean_session=[]

# for session in split_log:
#     clean_session.append(session.strip())

# print(clean_session)
##-------------------------------------------

# raw_order = "  Cement,  STEEL , sand , BRICKS , gravel  "

# clean_log=raw_order.strip().lower().replace('bricks', 'fly ash bricks').split(",")

# print(clean_log)

# clean_iteam=[]
# total_iteam=0

# for iteams in clean_log:
#     clean_iteam.append(iteams.strip())
#     total_iteam = len(clean_iteam)
    
    
# print(f"clean iteam : {clean_iteam}")
# print(total_iteam)

##------------------------------------------

# str="Rohit sharma "
# A=str[0:4]
# print(A)

##---------------------
""" List Data type
> mutable 
> stores multiple elements in single variable(integer, floot, string 
>it can contain another list inside it 
> written inside [ square brackets ]"""

# materials = ["cement", "sand", "bricks", "steel", "gravel"]

# materials[2]="fly ash bricks"
# print(materials)

# materials.append("water proof liquid")
# print(materials)

# materials.insert(1,"binding wire")
# print(materials)

# materials.remove("gravel")
# print(materials)
# materials.sort()


# first_iteam=materials[-6]
# print(f"1st iteam:  {first_iteam}")

# last_iteam=materials[-1]
# print(f"last iteam: {last_iteam}")

# total_iteam=len(materials)
# print(f"total iteam: {total_iteam}")

# materials.sort(reverse=True)

# print(materials)

##------------------------------------
# days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
# batch_code = "SLAB-DEC-2026-S1"

# week_on= days[ :3]
# print(week_on)
# week_end=days[-2:]
# print(week_end)

# A=batch_code[5:8]
# print(A)

# B=batch_code[9:13]
# print(B)

##------------------
""" Tuples 
> immutable 
>written inside (
> Allows Duplication ex (1,2,2,3)
> comma is must for single element (1, ) )"""

# slab_dims = (40, 30, 6)  
# curing_slots = ("morning", "afternoon", "evening", "morning")

# length, width,thickness =slab_dims

# area= length*width
# print(f"area of slab is : {area} sq ft , and thinkness of slab : {thickness}  ")
# count=curing_slots.count("morning")
# print(count)

# A= curing_slots.index("evening")
# print(A)

##-----------------------------------------
# phases = ("excavation", "foundation", "plinth", "columns", "slab", "brickwork", "plastering")

# basement=phases[0:3]
# print(f"base work:{basement}")

# strucker=phases[3:5]
# print(f"building strucker work : {strucker}")

# finishing=phases[5:]
# print(f"finishing : {finishing}")

# alternate=phases[::2]
# print(f"alternate phase : {alternate}")

# reversed=phases[::-1]
# print(reversed)
##-------------------------------
"""SET
> unordered = no indexing 
> unique= no duplicates
> set is mutable but its elements are immutable ( str, int, tuples)
uses {}"""


# suplier_a={"cement", "sand", "bricks", "steel", "sand"}
# suplier_b={"steel", "gravel", 'cement',"waterproof liquid"}

# print(suplier_a)

# suplier_a.add("binding wire")
# print(suplier_a)

# all_union=suplier_a.union(suplier_b)
# print(all)

# difference=suplier_a - suplier_b
# print(difference)

##--------------------------------

# day_1_list = ["ramesh", "suresh", "mahesh", "ramesh", "vijay", "suresh"]
# day_2_list = ["suresh", "amit", "vijay", "kiran", "amit"]

# A= set(day_1_list)
# B=set(day_2_list)

# day1=len(A)
# print(f"total workers on day 1 : {day1}")

# daily_worker=A.intersection(B)
# print(f"wokers who came on both days: {daily_worker}")

# day2 = B-A
# print(f"workers who came only on day 2: {day2} ")

# A.discard("mahesh")
# print(A)

##------------------------------------------------------
""" Dictionary
> store data in key:value pairs
> uses {} 
> cant have same key's 
> unordered 
> mutuable 
> No Duplicate 
"""
# expense={
#     "item":"cement",
#     "qty":100,
#     "rate": 300,
#     "paid": False
# }
# print(f"Item: {expense['item']}, Rate: {expense['rate']}")

# expense["total"]= expense["qty"] * expense["rate"]
# print(expense["total"])

# expense.update({"paid" : True})
# print(expense["paid"])

# print("\n--- Updated Record ---")
# for key, value in expense.items():
#     print(f"{key}: {value}")

##---------------------------------
# worker = {
#     "name": "ramesh",
#     "days": 5,
#     "daily_rate": 600
# }

# worker["total_pay"]=worker["days"] * worker["daily_rate"]
# print(worker["total_pay"])

# worker.update({"days":6})
# worker["total_pay"]=worker["days"] * worker["daily_rate"] # recalculating after updation

# for key,value in worker.items():
#     print(f"{key}: {value}")

##-------------------------------------------------

# expenses = [
#     {"item": "cement", "qty": 10, "rate": 380},
#     {"item": "sand", "qty": 2, "rate": 1500},
#     {"item": "bricks", "qty": 500, "rate": 8}
# ]

# grand_total=0

# for exp in expenses:
#     cost=exp["qty"]*exp["rate"]
#     print(f"{exp["item"]}: {cost}")
#     grand_total += cost 

# print(f"grand total: {grand_total}")

##-------------------------------------
# expenses = [
#     {"item": "cement", "qty": 10, "rate": 380, "paid": True},
#     {"item": "sand", "qty": 2, "rate": 1500, "paid": False},
#     {"item": "bricks", "qty": 500, "rate": 8, "paid": False},
#     {"item": "steel", "qty": 5, "rate": 650, "paid": True}
# ]

# pending_total=0

# for exp in expenses:
#     if not exp["paid"]:
#         cost=exp["qty"] * exp["rate"]
#         print(f"{exp["item"]}: {cost}")

#         pending_total+=cost
# print(f"pending total= {pending_total}")
##-------------------------------------------
# expenses = [
#     {"item": "cement", "qty": 10, "rate": 380, "paid": True},
#     {"item": "sand", "qty": 2, "rate": 1500, "paid": False},
#     {"item": "bricks", "qty": 500, "rate": 8, "paid": False},
#     {"item": "steel", "qty": 5, "rate": 650, "paid": True},
#     {"item": "water", "qty": 3, "rate": 200, "paid": False}
# ]

# paid_total=0
# pending_total=0
# pending_count=0

# for exp in expenses:
#     cost=exp["qty"] * exp["rate"]
#     if exp["paid"]:
#         paid_total+=cost
#     else:
#         pending_total+=cost
#         pending_count+=1

# print(f"total paid: {paid_total}")
# print(f"total pending: {pending_total}")
# print(f"pending bill count: {pending_count}")

##---------------------------------------------------

# expenses = [
#     {"item": "cement", "qty": 10, "rate": 380},
#     {"item": "sand", "qty": 2, "rate": 1500},
#     {"item": "bricks", "qty": 500, "rate": 8},
#     {"item": "steel", "qty": 5, "rate": 650}
# ]

# max_cost=0
# max_item= ""

# for exp in expenses:
#     cost=exp["qty"] * exp["rate"]
#     if cost>max_cost:
#         max_cost=cost   
#         max_item=exp['item']

# print(f"most expensive: {max_item}: {max_cost}")
##------------------------------------------------------
# project = {
#     "foundation": {"cement": 80, "steel_kg": 450, "done": True},
#     "slab": {"cement": 120, "steel_kg": 900, "done": False},
#     "brickwork": {"cement": 40, "steel_kg": 0, "done": False}
# }

# print(f"total cement bags for slab: {project["slab"]["cement"]}")

# project["slab"].update({"done":True})
# print(project["slab"]["done"])

# project["slab"]["water_proof_liters"]=50
# print(project.items())
##----------------------------------------
# site_budget = {
#     "excavation": {"labor": 15000, "material": 5000},
#     "foundation": {"labor": 30000, "material": 65000},
#     "slab": {"labor": 45000, "material": 120000}
# }

# total_spent=0

# for phase, costs in site_budget.items():
#     phase_total= costs["labor"] + costs["material"]
#     print(f"phase name: {phase}={phase_total}")
#     total_spent+=phase_total

# print(f"Total site spents: {total_spent}")

##----------------------------------------------

""""Combain practice question """

# expenses=[
#     {"category": "Cement", "cost": 3000},
#     {"category": "Sand", "cost": 3000},
#     {"category": "Cement", "cost": 1900},
#     {"category": "bricks", "cost": 4000},   
#     {"category": "Sand", "cost": 1500},
    
# ]

# total={}

# for exp in expenses:
#     cat=exp["category"] 
#     cost=exp["cost"]


#     if cat in total:
#         total[cat]+=cost
#     else:
#         total[cat]=cost

# print(total)
##----------------------

# s="swiss"
# counts={ }

# for ch in s:
#     if ch in counts:
#         counts[ch] +=1
#     else:
#         counts[ch]=1

# frist_unique=None 
# for ch in s:
#     for ch in s:
#         if counts[ch]==1:
#             first_unique=ch 
#             break

# print(counts)

##-------------------

# items = ["cement", "sand", "cement", "bricks", "cement"]

# total=0
# other_iteam=0

# for ch in items:
#     if ch =="cement":
#         total+=1
#     else:
#         other_iteam +=1



# print(total)
# print(other_iteam)
##------------------------

# items = ["cement", "sand", "cement", "bricks", "cement"]
# counts = {}


# for ch in items:
#     counts[ch]=1

# print(counts)
##-------------------
# workers = ["mason", "helper", "plumber", "mason"]
# present = {}
# count={}

# for w in workers:
#     if w in count:
#         count[w] += 1
#     else:
#         count[w] = 1

# print(present)
# print(count)

# tools = ["drill", "hammer", "drill", "saw", "hammer", "drill"]

# count = {}

# for T in tools:
#     if T in count:
#         count[T]+= 1
#     else:
#         count[T]=1

# print(count)

##--------------------
# deliveries=["sand","steel","cement", "sand","steel","sand"]

# count={}

# for material in deliveries:
#     if material in count:
#         count[material] += 1
#     else:
#         count[material] = 1

# print(count)

# vehicles = ["truck", "tractor ", "truck", "jcb", " tractor", "truck"]
# count = {}

# for material in vehicles:
#     if material in count:
#         count[material]+=1
#     else:
#         count[material]=1

# print(count)

# tasks = ["curing", " plaster", "curing", "wiring ", "plaster", "curing"]
# count = {}


# for t in tasks:
#     t=t.strip()
#     if t in count:
#         count[t]+=1
#     else:
#         count[t]=1

# print(count)

##------------------------
# nums=(1,4,9,16,25,49,64,81,100)

# x= int(input("Enter a number x: "))
# i=0
# while i<len(nums):
#     if nums[i]==x:
#         print(f"found at index:", i)
#     i+=1
##-------------------------------------

""" Functions"""

# def calculate_total(expenses):
#     total=0
#     for x in expenses:
#         if x >0 :
#             total += x 
            
#     return total

# bills = [500, 1200, -300, 800, 0]
# print(calculate_total(bills))

# def get_big_expenses(expenses, limit):
#     big=[]

#     for x in expenses:
#         if x > limit:
#             big.append(x)

#     return big

# bills=[500,1200,300,2500,800,1500]
# print(get_big_expenses(bills, 1000))

##---------------------------------------
# def material_cost(qty,rate,delivery=200):
#     total= (qty * rate) + delivery 
#     return total 


# print(material_cost(10,400))
# print(material_cost(10,400,500))
##---------------------------------------
# def count_materials(deliveries):
#     count={}
#     for x in deliveries :
#         x=x.strip()
#         if x in count:
#             count[x] +=1
#         else:
#             count[x]=1
            
#     return count


# print(count_materials(deliveries = ["cement", " sand ", "cement", "brick", "sand", "cement "]))

##--------------------------------------------
# def calc_overtime(hour_list, normal_limit=8, extra_rate=150):
#     total_pay=0
#     for h in hour_list:
#         if h > normal_limit:
#             extra_hours= h - normal_limit
#             total_pay += extra_hours * extra_rate

#     return total_pay

# shift = [8, 10, 6, 11, 9]
# print(calc_overtime(shift))           # Expected: 900
# print(calc_overtime(shift, 8, 200))   # Expected: 1200
##--------------------------------------------------------

# def low_stock_items(inventory, min_qty =10):
    
#     low=[]

#     for m , qty in inventory.items():
#         if  qty < min_qty:
#             low.append(m)

#     return low

# site_stock = {"cement": 25, "sand": 5, "bricks": 8, "steel": 15, "tiles": 3}
# print(low_stock_items(site_stock))
# print(low_stock_items(site_stock, 6))

##--------------------------------------

# def low_stock_order_checking(materials , min_qty=10):
#     items=[]
#     for name, qty in materials.items():
#         if qty< min_qty:
#             items.append(name)

#     return items
# site_stock = {"cement": 25, "sand": 5, "bricks": 8, "steel": 15, "tiles": 3}
# print(low_stock_order_checking (site_stock , 5))

##------------------------------------------------
# def expensive_materials(prices, limit =500):
#     rich_stock=[]
#     for item, rates in  prices.items():
#         if rates >=limit:
#             rich_stock.append(item)

#     return rich_stock

# rates = {"cement": 420, "steel": 650, "paint": 500, "sand": 180, "tiles": 720}
# print(expensive_materials(rates))
# print(expensive_materials(rates, 600))

##------------------------------------
# def apply_discount(prices,discount=50):
#     discounted={}
#     for item, rate in prices.items():
#         new_value = rate - discount
#         discounted[item]=new_value

#     return discounted

# rates = {"cement": 420, "steel": 650, "paint": 500}
# print(apply_discount(rates))
# print(apply_discount(rates, 100))

##-----------------------------------
def apply_hike(prices, limit=500, hike=50):
    updated_price={}

    for material, rate in prices.items():
        if rate <limit:
            new_value=rate + hike
            updated_price[material]=new_value
        else:
            updated_price[material]=rate
    return updated_price

rates = {"cement": 420, "steel": 650, "paint": 500, "sand": 180}
print(apply_hike(rates))
print(apply_hike(rates, 600, 100))
