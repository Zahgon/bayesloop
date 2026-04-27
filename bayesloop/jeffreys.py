"""
This file provides a single function that uses SymPy to determine the Jeffreys prior of an arbitrary probability
distribution defined within SymPy.
"""
from __future__ import division, print_function
try:
    import numpy as np
    import sympy.abc as abc
    from sympy.stats import density
    from sympy import Symbol, Matrix, simplify, diff, integrate, summation, lambdify
    from sympy import ln, sqrt
    from .helper import freeSymbols
    from .exceptions import ConfigurationError, PostProcessingError
except Exception:
    pass
def getJeffreysPrior(rv):
    pass

def computeJeffreysPriorAR1(study, t=1):
    pass
