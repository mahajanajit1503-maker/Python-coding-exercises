# ******************************************************************************************************
#  
#  Q) Write a progaram that accpet one value and print sum of that number
#  
# ******************************************************************************************************


def Display(num):
   reverse = 0

   for i in range(num , 0 , -1):
    #  print(i)
     print(i , end=" ") 
    #  end=" " tells print() to put a space after each number instead of starting a new line.
     
        


def main():
  no = int(input("Enter number of elements :"))
  Display(no)
  

if __name__ =="__main__":
  main()