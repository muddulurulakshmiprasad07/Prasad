# try:
    # p = int(input("Enter your principal amount: "))
    # t = int(input("Enter the duration: "))
    # r = 10
    # si = (p * t * r) / 100
    # print("Simple Interest =", si)
# except ValueError:
    # print("Please provide a numerical value")
    # print("Secure connection has been closed to the bank server")     (exception handling except value)

# try:
    # p = int(input("Enter your principal amount: "))
    # t = int(input("Enter the duration: "))
    # r = 10
 # except ValueError:
    # print("Please provide a numerical value")
# else:
    # si = (p * t * r) / 100
    # print("Simple Interest =", si)
    # print("Secure connection has been closed to the bank server")      (exception handling except & else value)

#types of exception  

#print("Execution started normally")
#lst = [10, 20, 0, 40, 50]
#d = {1: 'c', 2: 'java', 3: 'python', 4: 'c++'}
#try:
   # r = int(input("Enter the rank of the language: "))
   # print(d[r])
   # num = int(input("Enter the index of numerator: "))
   # den = int(input("Enter the index of denominator: "))
   # print(lst[num] / lst[den])
#except KeyError:
   # print("Key does not exist")
#except IndexError:
   # print("Index out of bounds")
#except ZeroDivisionError:
   #except ValueError:
    #print("Please enter numerical values")
#except Exception:
   # print("Hey, some issue occurred")
#print("Execution terminated normally")

#raise value error
#def validate(mob):
   # if len(mob) == 10:
      #  print("valid mobile number")
    #else:
      #  raise ValueError
#def main():
   # mob = input()
  #  validate(mob)
#main()   

#finally block
#def fun(x):
    #try:
      #  res = 100/x
       # print("inside try")
   # except:
       # print("inside except")
    #else:
       # print("inside else")
    #finally:
     #   print("inside finally")
#def main():
  #  x = int(input("enter x: "))
   # fun(x)
#main()
  
