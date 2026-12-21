# ********************************************************************
#  
#  Q) Write a to display memory address,size,data type by user input
#  
# ********************************************************************

from sys import getsizeof

def main():
  value1 =int(input("Enter a int value 1 :"))
  value2 =float(input("Enter a float value 1 :"))
  value3 =str(input("Enter a string value 1 :"))
  
  print(value1)
  print(value2)
  print(value3)

  print(type(value1))
  print(type(value2))
  print(type(value3))

  print(id(value1))
  print(id(value2))
  print(id(value3))

  print(getsizeof(value1))
  print(getsizeof(value2))
  print(getsizeof(value3))



if __name__ =="__main__":
  main()