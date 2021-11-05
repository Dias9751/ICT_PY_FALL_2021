weight= float(input("weight = "))
height= float(input("height = "))
BMI = float('%.1f'%(weight / height / height))
if BMI < 18.5:
    print ("Your BMI is", BMI, "you are underweight")
elif BMI >=18.5 and BMI <=25:
    print ("Your BMI is", BMI, "you have a normal weight")
elif BMI>25 and BMI<=30:
    print ("Your BMI is", BMI, "you are slightly overweight")
elif BMI>30 and BMI<=35:
    print ("Your BMI is", BMI, "you are obese")
else:
    print ("Your BMI is", BMI, "you are clinical obese")

    