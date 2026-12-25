
checksqure= lambda no: (no *no)


def main():
  Data = [1,2,3,4,5,6]
  print("Input data :", Data)

  fdata =list(map( checksqure,Data))
  print("squre of each number :",fdata)
  
if __name__ == "__main__":
  main()