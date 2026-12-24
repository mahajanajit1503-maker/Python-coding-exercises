# ******************************************************************************************************
#  
#  Q) Write a progaram that accpet one value and print that many numbers starting from 1 
#  
# ******************************************************************************************************


def Display(num):
  for i in range(1 ,num +1,1):
    print(i)



def main():


  no = int(input("Enter number of elements :"))
  Display(no)
  

if __name__ =="__main__":
  main()