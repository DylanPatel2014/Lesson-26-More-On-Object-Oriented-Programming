class UPPER_CASE:
    def __init__(self):
        self.str1=""
    def get_String(self):
        self.str1=input("Enter a word:")
    def print_string(self):
        print("Result is",self.str1.upper())
str1=UPPER_CASE()
str1.get_String()
str1.print_string()