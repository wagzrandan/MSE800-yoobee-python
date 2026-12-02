
height=float(input("Enter your height in Meters:  "))
weight=float(input("Enter your weight in Kilograms:  "))

bmi=weight/(height*height)

if bmi<18.5:
    interpretation= "You are Underweight"
elif bmi>=18.5 and bmi<25:
    interpretation= "You are Normal"
elif bmi>=25 and bmi<30:
    interpretation= "You are Overweight"
else:
    interpretation= "You are Obese"

print(f"Your BMI is: {bmi:.2f}, {interpretation}")
