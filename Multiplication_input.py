# ********************************************************************
#  
#  Q) Write a function to accept two number and return there multiplaction 
#  
# ********************************************************************
def Multiplacation(No1 ,NO2):
   Result=No1*No1
   return Result

def main():
  value1=int(input("Enter a value 1 :"))
  value2=int(input("Enter a value 2 :"))

  ans = Multiplacation(value1,value2)

  print(ans)
  
if __name__ == "__main__":
  main()