# ******************************************************************************************************
#  
#  Q) Write a progaram that accpet one value and print factorial of that number
#  
# ******************************************************************************************************

def Display(num):
   sum = 1
   for i in range(1 , num + 1 , 1):
     sum = sum * i
     print(sum)


def main():
  no = int(input("Enter number of elements :"))
  Display(no)
  

if __name__ =="__main__":
  main()