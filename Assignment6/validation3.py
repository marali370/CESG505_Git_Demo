"""
HOW TO run this test:

From the command line:
    execute
    $ python -m unittest -v validation2.py

    You may need to execute python3 (or python3.exe on Windows)

From PyCharm:
    1) under menu item "Run" select "Run" to run validation2 once
    2) under menu item "Run" select "Edit configuration"
    3) in the "Parameters" field, enter -v
    4) run again in PyCharm
"""

import unittest

from plateelement import *

class TestPlateElement(unittest.TestCase):

    def setUp(self):
        # define sample values
        f = open('Assignment6/examples.csv','r')

        # you need to read and organize the test cases
        self.tests = []
        for line in f:
            pass   # ... THIS IS YOUR JOB
            vals = [ float(x) for x in line.split(',') ]
            X1 = np.array(vals[0:2])
            X2 = np.array(vals[2:4])
            X3 = np.array(vals[4:6])
            params = {'E':vals[6], 'nu':vals[7]}
            U1 = np.array(vals[8:10])
            U2 = np.array(vals[10:12])
            U3 = np.array(vals[12:14])
            F1 = np.array(vals[14:16])
            F2 = np.array(vals[16:18])
            F3 = np.array(vals[18:20])
            element = PlateElement(X1,X2,X3,params)
            element.setDisp(U1,U2,U3)
            self.tests.append([element,F1,F2,F3])

        f.close()

    def test_F1(self):
        # your job to implement this test
        for element, F1, F2, F3 in self.tests:
            myF1 = element.getF1()
            self.assertAlmostEqual(myF1[0], F1[0])
            self.assertAlmostEqual(myF1[1], F1[1])
        # raise NotImplementedError

    def test_F2(self):
        # your job to implement this test
        for element, F1, F2, F3 in self.tests:
            myF2 = element.getF2()
            self.assertAlmostEqual(myF2[0], F2[0])
            self.assertAlmostEqual(myF2[1], F2[1])
        # raise NotImplementedError

    def test_F3(self):
        # your job to implement this test
        for element, F1, F2, F3 in self.tests:
            myF3 = element.getF3()
            self.assertAlmostEqual(myF3[0], F3[0])
            self.assertAlmostEqual(myF3[1], F3[1])
        # raise NotImplementedError

if __name__ == '__main__':
    unittest.main()