
Cube =lambda no1  : True if(no1 %2 != 0) else False



def main():
  value1=int(input("enter a value 1 :"))
  
  ans =Cube(value1)
  print(" it;s a odd number :",ans)
if __name__ == "__main__":
  main()