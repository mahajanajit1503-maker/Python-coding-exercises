# ******************************************************************************************************
#  
#  Q) Write a progaram that accpet one value and print count of that digit in that number
#  
# ******************************************************************************************************


def Display(num):

  print("Total digits:",len(str(num)))   # you want to conver int to string 


  # count = len(str(num))

  # print("Total digits:", count)



   


def main():

  # Display()
  no = int(input("Enter number of elements :"))
  Display(no)
  

if __name__ =="__main__":
  main()