while(True):

    while(True):
        x = input(f"please input your first value: " )
        xl = x.lower()
        
        try:
            xfloat = float(x)
            break

        except:
            if(xl == "quit"):
                quit()
            else:
                print("not a usable input, try again")

    while(True):
        y = input(f"please input your second value: " )
        yl = y.lower()

        try:

            yfloat = float(y)
            break
                    
        except:
            if(yl == "quit"):
                quit()
            else:
                print("not a usable input, try again")

    while(True):
        operation = input(f"what kind of operation would you like to do? ADD, SUBTRACT, MULTIPLY, or DIVIDE: ")
        ol= operation.lower()

        if (ol == "add"):
                z = xfloat + yfloat
                print("your result is: " , z)
                break
                
        elif (ol == "subtract" or ol == "sub"):
                z = xfloat - yfloat
                print("your result is: " , z)
                break
                
        elif (ol == "multiply" or ol == "mult"): 
                z = xfloat * yfloat
                print("your result is: " , z)
                break
                
        elif (ol == "divide" or ol == "div"): 
            if(yfloat == 0):
                print("Cannot divide by zero")
                break
            else:
                z = xfloat / yfloat
                print("your result is: " , z)
                break
        
        elif(ol == "quit"):
                quit()
                
        else:
            print("not a usable function try again")

    while(True):
            user = input("Do you want to continue y/n " )

            if(user.lower() == "y" or user.lower() == "yes"):
                break

            elif(user.lower() == "n" or user.lower() == "no"):
                quit()

            else:
                print("not a usable input try again " )
             

