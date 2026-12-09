from classes import fileManager
from classes import testClass
from classes import testMenu
from classes import mainMenu
import os
#with open("test.txt") as f:
#    data = f.read()

end = False



def main():
    #This was for an assignment in class. will remove later
    # test = testClass.TestClass()
    # name = input()
    # description = input()
    # owner = input()
    # test.numberAdd(testString = name, testStringTwo = description, testStringThree = owner)
    
    
    r = fileManager.FileManager(r"Birthday\Friends\testFile", "r")
    w = fileManager.FileManager(r"Birthday\Friends\testFile", "w")
    a = fileManager.FileManager(r"Birthday\Friends\testFile", "a")
    
    
    testWindow = testMenu
    
    
    while end == False:
        print("give an action to perform")
        nextAction = input()
        match nextAction:
            case "read":
                    with r as reader:
                        print(reader.read())

            case "write":
                    with w as writer:
                        tempInput = input()
                        writer.write("\n" + tempInput)
            case "append":
                    with a as appender:
                        tempInput = input()
                        appender.write("\n" + tempInput)
            case "exit":
                break
#this is a test for my commit verification on github
print("this is a test")
print("this is another test")
print("hopefully this is the last test please")
print("this test is after leaving class on monday")
print("now this is the real test")

main()



