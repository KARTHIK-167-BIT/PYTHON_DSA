from math import ceil
Distance=float(input("Enter distance"))
mileage=float(input("mileage per liter"))
Fuel_price=int(input("Enter price of fuel per liter"))
toll_charge=int(input("Enter toll price"))
wages=int(input("Daily wages for driver"))
budget=int(input("Enter total budget"))
days=ceil(Distance/500)
Fuel_cost=(Distance/mileage)*Fuel_price
Driver_cost=wages*days
Total_trip_cost=Fuel_cost+toll_charge+Driver_cost
print("Total budget=",Total_trip_cost)
if(Total_trip_cost>budget):
    print("OVER BUDGET by",Total_trip_cost-budget)
else:
    print("BUDGET SAVE by",budget-Total_trip_cost)