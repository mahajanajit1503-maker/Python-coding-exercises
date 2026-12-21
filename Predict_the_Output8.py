# ********************************************************************
#  
#  Q). Explain how number are converted internally
#  
# ********************************************************************

def main():
  ba= bytearray([65,66,67])
  ba[0]=97
  print(ba)
  
if __name__ =="__main__":
  main()

# -> bytearray(b'aBC')
#  due to bytearray bec byte ha mutable and bytearray ha immutable 