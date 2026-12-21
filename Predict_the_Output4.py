# ********************************************************************
#  
#  Q) Explain the reason for change / no change in id().
#  
# ********************************************************************


def main():
  s= "python"
  print(id(s))
  s= s + "3"
  print(id(s))

if __name__ =="__main__":
  main()

# in this case 
# 4371837792
# 4383701680
# id can be change bec 
#  new object creation after any operation that modify the string
# it's allocated new memory address 
