# rates per kilometer
price_list = {
    "economy": 10,
    "premium": 18,
    "suv": 25
}

#calculate fare function
def calculate_fare(distance, vehicle, hour):
    rate = price_list[vehicle]
    total = distance * rate

    # check for busy hours pricing
    if 17 <= hour <= 20:
        total = total * 1.5
        surge = True
    else:
        surge = False

    return total, surge


# taking input from Coustomer
print("----- CityCab Fare Calculator -----")

vehicle = input("Enter Preferred vehicle type (economy/premium/suv): ").lower()

if vehicle not in price_list:
    print("Service not available right Now !")
else:
    try:
        distance = float(input("Enter distance in km: "))
        hour = int(input("Enter hour (0-23): "))

        if distance <= 0 or hour < 0 or hour > 23:
            print("Invalid input values!")
        else:
            fare, surge_applied = calculate_fare(distance, vehicle, hour)

            # showing ride summary
            print("\n------ Receipt ------")
            print("Vehicle  :", vehicle.capitalize())
            print("Distance :", distance, "km")
            print("Rate     : Rs", price_list[vehicle], "per km")

            if surge_applied:
                print("Surge    : Applied (1.5x)")
            else:
                print("Surge    : Not Applied")

            print("Total    :", round(fare, 2), "₹")
            print("---------------------")

    except:
        print("Please enter valid numbers!")