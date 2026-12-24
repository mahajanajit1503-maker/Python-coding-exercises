# ******************************************************************************************************
#  
#  Q) Write a progaram ehich accpet input length and width and find area of reactangle
#  
# ******************************************************************************************************

def Area(len,width ):
  result = len * width
  return result


def main():
  len = int(input("enter a length :"))
  width = int(input("enter a width:"))
  ans =Area(len , width)
  print(" area of rectangle is :", ans)
  

if __name__ == "__main__":
  main()