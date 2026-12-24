# ******************************************************************************************************
#  
#  Q) Write a progaram that accpet one value and print it's Prime or not 
#  
# ******************************************************************************************************


def Display(num):
  if(num > 1):
      for i in range(2,num):
        if num % i == 0:
         print(" it not prime")
         break
      else:
          print(" it's a prime")

  else:
     print("it not prime ")
          
   


def main():
  no = int(input("Enter number of elements :"))
  Display(no)
  

if __name__ =="__main__":
  main()