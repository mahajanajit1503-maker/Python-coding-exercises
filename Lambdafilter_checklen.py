
checklen =lambda no: len(no) > 5


def main():
  Data = ["pyhon ","java ", "ajshree" , "ajmahaja" , "mahajan", "c " , "c++"]
  print("Input data :", Data)

  fdata =list(filter( checklen,Data))
  print(" list of strinf is greater than 5  :",fdata)
  
if __name__ == "__main__":
  main()