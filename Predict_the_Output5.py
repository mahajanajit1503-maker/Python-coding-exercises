# ********************************************************************
#  
#  Q) what does this happend 
#  
# ********************************************************************

def main():
  d ={ 1:"one ", 1:"ONE", 2:"Two"}
  print(d)
if __name__ =="__main__":
  main()

# -> {1: 'ONE', 2: 'Two'}
#   dictionary key should be unique 
#  so that in this case second value override first value for uniqueness (1 : , 1; )