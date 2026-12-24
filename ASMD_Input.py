# ********************************************************************
#  
#  Q) Write a program accept two number and perform add , sub , multi , div operation
#  
# ********************************************************************
def add(No1 ,NO2):
   Result=No1+No1
   return Result
def sub(No1 ,NO2):
   Result=No1-No1
   return Result
def Multi(No1 ,NO2):
   Result=No1*No1
   return Result
def div(No1 ,NO2):
   Result=No1/No1
   return Result

def main():
  value1=int(input("Enter a value 1 :"))
  value2=int(input("Enter a value 2 :"))

  ans = add(value1,value2)
  print(ans)

  ans = sub(value1,value2)
  print(ans)
  
  ans = Multi(value1,value2)
  print(ans)

  ans = div(value1,value2)
  print(ans)
  
if __name__ == "__main__":
  main()