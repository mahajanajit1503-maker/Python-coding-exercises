# ******************************************************************************************************
#  
#  Q) Write a progaram which accpet input as a grade and nd condition applide
#  
# ******************************************************************************************************

def Display(no):
  if(no>=75):
    print("Distinction")
  elif(no >=60):
    print("First Class")
  elif(no >=50):
     print("second Class")
  elif(no<50):
    print("FAil")
  else:
    print("FAil error")


  

def main():
  grade= int(input("enter your grade :"))
  Display(grade)
 

if __name__ == "__main__":
  main()