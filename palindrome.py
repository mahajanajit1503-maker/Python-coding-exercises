# ******************************************************************************************************
#  
#  Q) Write a progaram that accpet one value and print palindrome
#  
# ******************************************************************************************************


def Display(num):
   reverse = 0

   for i in str(num)[::-1]:
        reverse = reverse * 10 + int(i)

   print("Reverse number:", reverse)


def main():
  no = int(input("Enter number of elements :"))
  Display(no)
  

if __name__ =="__main__":
  main()