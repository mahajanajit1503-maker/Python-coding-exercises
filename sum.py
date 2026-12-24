# ******************************************************************************************************
#  
#  Q) Write a progaram that accpet one value and print sum of that number
#  
# ******************************************************************************************************


def Display(num):
  sum = 0
  for i in str(num):
    sum = sum + int(i) 
    
  print(sum)




def main():
  no = int(input("Enter number of elements :"))
  Display(no)
  

if __name__ =="__main__":
  main()