# ******************************************************************************************************
#  
#  Q) Write a progaram one  function chkgreater() that accept two value and print greater number 
#  
# ******************************************************************************************************

def ChkGreater(no1 , no2):
  if(no1>no2):
    print(" Greter no is : ",no1)
  else:
    print("Greter no is :", no2)
  


def main():
  a=int(input("Enter a first no :"))
  b=int(input("Enter a first no :"))
  ChkGreater(a,b)

if __name__ == "__main__":
  main()