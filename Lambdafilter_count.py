
checkeven =lambda no: (no % 2==0)


def main():
  Data = [1,2,3,4,5,6]
  print("Input data :", Data)

  fdata =len(list(filter( checkeven,Data)))
  print(" list of even  number :",fdata)
  
if __name__ == "__main__":
  main()