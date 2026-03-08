class ir_str:
    def __init__(self):
        self.str=""
    def getmessage(self) :
        self.str=input("enter your message")
    def printmessage(self):
        print("your message is", self.str.upper())
ob=ir_str()
ob.getmessage()
ob.printmessage()             