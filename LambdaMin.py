
Cube =lambda no1 ,no2 : no1 if(no1<no2) else no2



def main():
  value1=int(input("enter a value 1 :"))
  value2=int(input("enter a value 2:"))
  ans =Cube(value1 , value2)
  print(" minimum value  is :",ans)
if __name__ == "__main__":
  main()