#pytest is a testing framework for Python that allows you to write simple and scalable test cases for your code. It is widely used for unit testing, functional testing, and integration testing.

# def login():
#     print("Login executing...")
#
# def logout():
#     print("Logout executing...")
#
# login()
# logout()

#########to execute the function we should give a function call
# class Sample:
#     def login(self):
#         print("Login executing...")
#
#     def logout(self):
#         print("Logout executing...")
# s_obj=Sample()
# s_obj.login()
# s_obj.logout()
# to execute the class, we should create the object and call the attributes using the object
##############################################################
'''
## pip install pytest
Pytest is a unit testing framework.
Testing the small portion of the entire program is called unit testing.
Rules to execute the function without giving the function call
1. The file name should start with test_filename.py or end with filename_test.py
2. The function name should start with test_functionname Eg: def test_funcname():
3. The class name should start with Testclassname Eg: class TestSample:

# pytest test_basics.py (to execute the file)
#pytest test_basics.py -v (to execute the file in verbose mode)
#pytest -v -s test_basics.py (to execute the file in verbosity mode with print statements)
# pytest -v -s test_basics.py::test_login (to execute the specific function in verbosity mode with print statements)
# pytest -v -s -k login test_basics.py (to execute the specific function
'''
# def test_login():
#     print("Login executing...")
#
# def signup():
#     print("Signup executing...")
# # signup()  ## this function will not execute because it is not following the rules of pytest
#
# def test_logout():
#     print("Logout executing...")

# right click and open in Terminal and verify the path is correct or not
#####################################Eample 2#########################################

# def test_login():
#     print("Login executing...")
#     def test_logout():
#         print("Logout executing...")
# only test_login function will execute because test_logout function is defined inside the test_login function
# in case of nested function pytest only executes the outer function pytest cannot recognize the inner function
# you cannote create a nested function in pytest

#####################################Eample 3#########################################
# def test_login():
#     raise Exception("some error occured in login function")
#
# def signup():
#     print("Signup executing...")
# # signup()  ## this function will not execute because it is not following the rules of pytest
#
# def test_logout():
#     print("Logout executing...")

#Error in one test case will not affect the execution of other test cases


#################################Example 4#########################################
# def test_login():
#     print("Login executing...")
#
# def test_signout():
#     print("Logout executing...")
#
# test_login()
# test_signout()
#In the above example both the functions will execute because we have given the function calls
#But in pytest we should not give the function calls

#################################Example 5#########################################
# def test_add(a,b):          #your test functions do not accept any parameters
#     print("Addition is:", a+b)

#################################Example 6#########################################
class TestSample:
    def test_login(self):
        print("Login executing...")

    def test_logout(self):
        print("Logout executing...")

# when we create object of test class, the execution will happen twice.










