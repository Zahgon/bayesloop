"""
Since one might not only be interested in the individual (hyper-)parameters of a bayesloop study, but also in arbitrary
arithmetic combinations of one or more (hyper-)parameters, a parser is needed to compute probability values or
distributions for those derived parameters.
"""

from __future__ import print_function, division

try:
    import pyparsing as pp
    import re
    import operator
    import numpy as np
    import scipy.special as sp
    from tqdm.auto import tqdm
    from .exceptions import ConfigurationError
except Exception:
    np = type("np", (), {"ndarray": object})()
    pp = None
    sp = None
    tqdm = lambda x, **kw: x


class Parameter(np.ndarray):
    """
    Behaves like a Numpy array, but features additional attributes. This allows us to apply arithmetic operations to
    the grid of parameter values while keeping track of the corresponding probability grid and the parameter's origin.
    """

    def __new__(cls, values, prob, name=None, time=None, study=None):
        pass

    def __array_finalize__(self, obj):
        pass


class HyperParameter(Parameter):
    """
    Behaves like a Numpy array, but features additional attributes. This allows us to apply arithmetic operations to
    the grid of hyper-parameter values while keeping track of the corresponding probability grid and the
    hyper-parameter's origin.
    """

    pass


class Parser:
    """
    Computes derived probability values and distributions based on arithmetic operations of (hyper-)parameters.

    Args:
        studies: One or more bayesloop study instances. All (hyper-)parameters in the specified study object(s) will be
            available to the parser.

    Example:
    ::
        S = bl.Study()
        ...
        P = bl.Parser(S)
        P('sqrt(rate@1910) > 1.')

    """

    def __init__(self, *studies):
        pass

    def _evaluate(self, parsedString):
        pass

    def _convert(self, string):
        pass

    def _operation(self, symbol, a, b):
        pass

    def __call__(self, query, t=None, silent=False):
        pass
