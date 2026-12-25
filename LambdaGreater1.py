
Cube =lambda no1 ,no2 : no1 if(no1>no2) else no2

# check = lambda n: "Even" if n % 2 == 0 else "Odd"

def main():
  value1=int(input("enter a value 1 :"))
  value2=int(input("enter a value 2:"))
  ans =Cube(value1 , value2)
  print(" grater is :",ans)
if __name__ == "__main__":
  main()