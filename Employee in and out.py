class employee:
    def __init__(self):
        print("Employee created")
    def __del__(self):
        print("Destructor called")
def create_object():
    print("Making object")
    ob=employee()
    print("Function ending")
    return ob
print("Calling create_object function")
ob=create_object()
print("Program ends")