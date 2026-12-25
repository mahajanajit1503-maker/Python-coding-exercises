
Cube =lambda no1 ,no2,no3: no1 if(no1>no2 and no1 >no3) else no2 if(no2>no1 and no2 >no3) else no3

#  ther is not elif 

def main():
  value1=int(input("enter a value 1 :"))
  value2=int(input("enter a value 2:"))
  value3=int(input("enter a value 3:"))
  
  ans =Cube(value1 , value2,value3)

  print(" grater is :",ans)
if __name__ == "__main__":
  main()