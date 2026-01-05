from functions.get_file_content import get_file_content

def output():

   test = get_file_content("calculator", "main.py")
   print("Result for main.py:")
   print(test)
   print("")

   test = get_file_content("calculator", "pkg/calculator.py")
   print("Result for 'pkg' directory:")
   print(test)
   print("")

   test = get_file_content("calculator", "/bin/cat")
   print("Result for '/bin' directory:")
   print(test)
   print("")

if __name__ == "__main__":
   output()
