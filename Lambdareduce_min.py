from functools import reduce

number =lambda no1 , no2: no1 if (no1<no2) else no2


def main():
  Data = [1,2,3,4,5,6]
  print("Input data :", Data)

  fdata =reduce( number ,Data)
  print(" list of even  number :",fdata)
  
if __name__ == "__main__":
  main()