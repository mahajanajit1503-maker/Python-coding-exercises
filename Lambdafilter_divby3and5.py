
checkeven =lambda no: (no%3==0 and no%5 == 0)


def main():
  Data = [3,5,15,25,30,45,60]
  print("Input data :", Data)

  fdata =list(filter( checkeven,Data))
  print(" list of even  number :",fdata)
  
if __name__ == "__main__":
  main()