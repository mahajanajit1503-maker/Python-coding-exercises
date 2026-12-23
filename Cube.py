# ******************************************************************************************************
#  
#  Q) Write a progaram that accpet one value and print the Cube of that value
#  
# ******************************************************************************************************

def ChkSquare(no1):
  sq = no1*no1*no1
  return sq
  


def main():
  a=int(input("Enter a number :"))

  ans=ChkSquare(a)
  print(" Squeare is :",ans)
  

if __name__ == "__main__":
  main()