#My first calculator!!
#Ask the user to enter two numbers
num1 = float(input("enter the first number"))
num2 = float(input("enter the second number"))

#Ask the user to choose an operation
operation = input("choose an operation(addition,subtraction,multiplication,division)")

#Perform the operation and print the results
#Addition
if operation == "addition":
    result= num1 + num2
    print("sum",result)

#Subtraction
elif operation == "subtraction":
        result= num1- num2
        print("difference",result)

#Multiplication
elif operation == "multiplication":
      result = num1*num2
      print("product",result)

#Division
elif operation == "division":
# Assume that the number will not be divided by zero
       result = num1/num2
       print("quotient",result)
      
      

else:
     print("invalid operation")

#Run the code then enter the two numbers.
#And just like that I have made my calculator.





