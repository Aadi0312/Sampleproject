def add(a,b):
    return a+b
def average(numbers):
        if not numbers:
              return 0
        return sum(numbers)/len(numbers)
if __name__=="__main__":
      # Runs only when math_tools.py is executed directly
      print("Testing addition :",add(10,50))
      print("Testing average :",average([20,25,30]))