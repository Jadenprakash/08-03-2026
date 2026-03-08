class sample:
    def __init__(self):
        print("I am inside constructer")
    def __del__ (self):    
        print("I am the  destructer")
def create_object():
    print("I am inside create object function")
    ob=sample()
    print("I have created the object")
    return ob
print("i shall start the program")
ob=create_object()        
print("I have ended the program")