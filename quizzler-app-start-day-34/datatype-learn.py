age: int
name: str
height: float
is_human: bool

def police_check(age: int) -> bool:
    if age > 18:
        can_drive = True
    else:
        can_drive = False
    return can_drive

print(police_check(19))


















# PyCharm would have provided more inforamtion about safety

if police_check(12):
    print("You may pass")
else:
    print("pay a fine or spend the night in jail.")




age = "twelve"

# Type Hints in Python:
    # A useful feature when you for example wants 
    # This type has a lot of benefits like making your IDE, e.g; PyCharm to help you spot potential bugs and keep your code safer and spend less time debugging and more time writing code
    # An Example of Type Hints:
    
def greeting(name: str) -> str:
    return 'Hello ' + name
    
    # The str after -> means we declaring a variable for the return type of a function
    # name: str is we declaring the parameter of the 