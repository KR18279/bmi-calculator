#BMI Calculator
        
def metric_calculator():
    while True:
        weight_kg = float(input("Please enter your weight in kilograms:\n"))
        height_m = float(input("Please enter your height in metres:\n"))
        bmi = weight_kg / (height_m ** 2)
        print(f"Your BMI is {bmi}")

        again = input("Would you like to try again? Type (y) for yes and (n) for no!").lower()
        if again == "n":
            return
        while again not in("y","n"):
            again = input("Only type (y) for yes and (n) for no!").lower()
            
            if again == "n":
                return

def imperial_calculator():
    while True:

        weight_lbs = float(input("Please enter your weight in pounds:\n"))
        height_inches = float(input("Please enter your height in inches:\n"))
        bmi = (weight_lbs / (height_inches ** 2)) * 703
        print(f"Your BMI is {bmi}")

        again = input("Would you like to try again? Type (y) for yes and (n) for no!").lower()
        if again == "n":
            return
        while again not in("y","n"):
            again = input("Only type (y) for yes and (n) for no!").lower()
            
            if again == "n":
                return




def main_screen():
    while True:
        weight_units = input("Would you like to use metric (m) or imperial (i) units?: ").lower()

        if weight_units == "m":
            metric_calculator()
            break
        elif weight_units == "i":
            imperial_calculator()
            break
        else:
            print("Please only type (m) for metric and (i) for imperial")
 

def opening_screen():
    while True:
        start = input(
            "If you'd like to calculate your BMI (Enter y)\n"
            "If you'd like to exit the application (Enter n)\n").lower()
        if start == "y":
            main_screen()
            break
        elif start == "n":
            return
        else:
            print("please only write y or n\n")


print("Hello, this is a BMI calculator!\n")
opening_screen()
