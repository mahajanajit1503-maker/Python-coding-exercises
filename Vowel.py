# ******************************************************************************************************
#  
#  Q) Write a progaram that accpet one value and print Vowel and constant
#  
# ******************************************************************************************************

#In Python, in is called a membership operator. 
               #It checks whether a value exists inside a string, list, or other collection.
                            
               #- in → checks if a value is present.
               # - not in → checks if a value is absent.


def Display(ch):
   if ch in "aeiou":      
     print(" it's vowel")
   else:
     print("it's const")


def main():
  no = str(input("Enter number of elements :").lower())
  Display(no)
  

if __name__ =="__main__":
  main()