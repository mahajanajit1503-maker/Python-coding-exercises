# ******************************************************************************************************
#  
#  Q) Write a progaram that accpet one value and print the odd number till that number
#  
# ******************************************************************************************************

def Display(num):
   
   for i in range(0 , num , 1):
     if(i % 2 == 0):
       print(i+1)
    


def main():
  no = int(input("Enter number of elements :"))
  Display(no)
  

if __name__ =="__main__":
  main()