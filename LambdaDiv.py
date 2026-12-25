
Cube =lambda no1  : True if(no1 %5 == 0) else False



def main():
  value1=int(input("enter a value 1 :"))
  
  ans =Cube(value1)
  print(" this number is divisible by 5 :",ans)
if __name__ == "__main__":
  main()