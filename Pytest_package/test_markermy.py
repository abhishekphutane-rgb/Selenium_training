import pytest
# class TestSample:
#
#     def test_login(self):
#         print("login executing")
#     @pytest.mark.skip                   # to skip the test case
#     def test_reg(self):
#         print("reg executing")
#     @pytest.mark.skip(reason="not ready yet")       # to skip the test case with reason
#     def test_signup(self):
#         print("signup executing")
#
#     def test_logout(self):
#         print("logout executing")
'''
Note- when we decorate the entire class with @pytest.mark.skip, all the test cases inside that class will be skipped.
'''
#-----------------------------------------Skip if------------------------------------------------
# class TestSample:
#     def test_login(self):
#         print("login executing")
#
#
#     def test_reg(self):
#         print("reg executing")
#
#
#     @pytest.mark.skipif('p' in 'python', reason="condition is true")   # to skip the test case based on condition
#     def test_signup(self):
#         print("signup executing")
#
#
#     def test_logout(self):
#         print("logout executing")
# #--------------------------------If the condition is false
#     @pytest.mark.skipif('p' in 'Python', reason="condition is False")   # to skip the test case based on condition
#     def test_signupsecond(self):
#         print("signup executing")

#-----------------------------------------xfail------------------------------------------------
# class TestSample:
#     def test_login(self):
#         print("login executing")
#
#
#     def test_reg(self):
#         print("reg executing")
#
#
#     @pytest.mark.xfail                   # expected failure but test case is passed it will give as XPASS
#     def test_signup(self):
#         print("signup executing")
#
#
#     def test_logout(self):
#         print("logout executing")

#-----------------------------------------parametrize------------------------------------------------

@pytest.mark.parametrize("a,b", [(10,20), (30,40), (50,60)])
def test_add(a,b):
    print(a+b)