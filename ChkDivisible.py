# ******************************************************************************************
#  
#  Q) Write a progaram that accpet one value and ckeck whether is divisible by 3 and 5
#  
# ******************************************************************************************


def CkhDivisible(no):
  if(no % 3 == 0 and no % 5 == 0 ):
    print(" this number : ",no," is divisible by 3 and 5 ")
  else:
    print(" this number : ",no," is not divisible by 3 and 5 ")

def main():
  a=int(input("Enter a number :"))
  CkhDivisible(a)

if __name__ == "__main__":
  main()


  #  note - use operater like we need both true condition- and 
    #                       we need any one true condition - or
    #                      we need nor condition - not