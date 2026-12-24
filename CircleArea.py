# ******************************************************************************************************
#  
#  Q) Write a progaram ehich accpet input and find area of circle
#  
# ******************************************************************************************************

def Area(radiue , PI = 3.14 ):
  result = PI * radiue*radiue
  return result


def main():
  rad = int(input("enter a Radius :"))
 
  ans =Area(rad)
  print(" area of Circle is :", ans)
  

if __name__ == "__main__":
  main()