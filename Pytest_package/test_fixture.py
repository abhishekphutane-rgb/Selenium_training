import pytest

from training.Test import outer


# def outer():
#     def wrapper(*args, **kwargs):
#         print("wrapper function")
#
#     return wrapper
# @outer
# def login():
#     print("Hello User")

##Fixture function it nothing but a inbuilt decorator
#@pytest.fixture (autouse=True) # ### autouse=True means the fixture function will be executed automatically for all the test functions in the file
@pytest.fixture (scope="class", autouse=True) # This will run as per class
#@pytest.fixture (scope="module", autouse=True) # This will run as per module(python file)
### autouse=False means the fixture function will be executed only for the test functions which are using the fixture function
### if you want to use the fixture function in a test function you need to
def greet():                ### Fixture function name
    print("Good Morning")   ### Pre task
    # operations before yield will be executed first and are called setup operations
    ##setup: The set of operations which are performed before the actual task is called setup operations
    yield                  ### yield is a keyword which is used to separate the pre task and post task
    print("Good Evening")   ### Post task
   #operations after yield will be executed last and are called teardown operations
   #teatdown: The set of operations which are performed after the actual task is called teardown operations
## Fixture is always a function
#
# def test_login():
#     print("Login executing...")
#
#
# def test_logout():
#     print("Logout executing...")

## for each and ever function in class parameter is required
class TestSample:
    def test_login(self):
        print("Login executing...")

    def test_logout(self):
        print("Logout executing...")


class TestExample:
    def test_reg(self):
        print("Registration executing...")

    def test_logout(self):
        print("Logout executing...")

























