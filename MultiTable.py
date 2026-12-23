# ******************************************************************************************************
#  
#  Q) Write a progaram accpet one value and print multiplaction table of that number
#  
# ******************************************************************************************************

def Display(num):
  
  
  for i in range(0 , 11,1 ):
   print(num, "x", i, "=", num * i)

    

  
  

def main():
  no = int(input("Enter number of elements :"))
  Display(no)

if __name__ =="__main__":
  main()