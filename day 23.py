#def add(a,b):
   # print("addition:",a+b) #function add
    
#def sub(a,b):
    #print("subtraction:"a-b) #function sub
    
#add(10,5)
#sub(10,5)  #function calls

#line by line,top to bottom,
#the program is exectued. #line of execution

##python threading example
#import threading
#import time
#def study():
    #for i in range(3):
        #print("Studying...")
       # time.sleep(1)
#def music():
   # for i in range(3):
       # print("Listening to music...")
        #time.sleep(1)
#def download():
   # for i in range(3):
      #  print("Downloading notes...")
       # time.sleep(1)
       
# Creating threads
#t1 = threading.Thread(target=study)
#t2 = threading.Thread(target=music)
#t3 = threading.Thread(target=download)

# Starting threads
#t1.start()
#t2.start()
#t3.start()

# Waiting for all threads to complete
#t1.join()
#t2.join()
#t3.join()

#print("All tasks completed!")
