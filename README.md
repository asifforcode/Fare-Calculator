# CityCab Fare Calculator

A simple and efficient Python script to calculate taxi fares for the "CityCab" ride-sharing service. This tool provides a fare estimate based on the distance of the ride, the type of vehicle chosen, and the time of day.

## How It Works

The fare is calculated with a base rate that depends on the vehicle type. During peak evening hours, a surge pricing multiplier is applied to the base fare to get the final total.

### Vehicle Rates

| Vehicle Type | Rate per km |
|--------------|-------------|
| Economy      | ₹10         |
| Premium      | ₹18         |
| SUV          | ₹25         |

### Surge Pricing

- A **1.5x surge multiplier** is applied during peak hours.
- **Peak Hours:** 5:00 PM to 8:00 PM (17:00 to 20:00).

## Features

- **Dynamic Fare Calculation:** Fares are adjusted based on vehicle type and time.
- **Clear Receipt:** A formatted receipt is printed after each calculation, showing a full breakdown of the cost.
- **User-Friendly Input:** Prompts the user for all necessary details.
- **Error Handling:** Provides clear messages for invalid inputs, such as an unavailable vehicle type or non-numeric values.

## How to Use

1.  **Clone the repository:**
    Open your terminal and clone the repository to your local machine:
    ```bash
    git clone https://github.com/your-username/FareCalculator.git
    ```
    *(Replace `your-username` with your GitHub username.)*

2.  **Navigate to the project directory:**
    ```bash
    cd FareCalculator
    ```

3.  **Run the script:**
    Execute the script using Python:
    ```bash
    python fare_calculator.py
    ```

4.  **Follow the prompts:**
    The script will ask for the vehicle type, distance, and hour of the day. Enter the details to get your fare receipt.

## Example

Here is a sample run of the calculator:

```
----- CityCab Fare Calculator -----
Enter Preferred vehicle type (economy/premium/suv): suv
Enter distance in km: 10
Enter hour (0-23): 18

------ Receipt ------
Vehicle  : Suv
Distance : 10.0 km
Rate     : Rs 25 per km
Surge    : Applied (1.5x)
Total    : 375.0 ₹
---------------------
```
