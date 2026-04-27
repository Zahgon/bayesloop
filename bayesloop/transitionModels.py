"""
Transition models refer to stochastic or deterministic models that describe how the time-varying parameter values of a
given time series model change from one time step to another. The transition model can thus be compared to the state
transition matrix of Hidden Markov models. However, instead of explicitly stating transition probabilities for all
possible states, a transformation is defined that alters the distribution of the model parameters in one time step
according to the transition model. This altered distribution is subsequently used as a prior distribution in the next
time step.
"""
from __future__ import division, print_function
try:
    import numpy as np
    from scipy.signal import fftconvolve
    from scipy.signal import convolve2d
    from scipy.ndimage.filters import gaussian_filter1d
    from scipy.ndimage.interpolation import shift
    from scipy.stats import multivariate_normal
    from collections.abc import Iterable
    from copy import deepcopy
    from .exceptions import ConfigurationError, PostProcessingError
except Exception:
    pass
try:
    from inspect import getargspec
except ImportError:
    from inspect import getfullargspec as getargspec

class TransitionModel:
    """
    Parent class for transition models. All transition models inherit from this class. It is currently only used to
    identify transition models as such.
    """

class Static(TransitionModel):
    """
    Constant parameters over time. This trivial model assumes no change of parameter values over time.
    """

    def __init__(self):
        pass

    def __str__(self):
        pass

    def computeForwardPrior(self, posterior, t):
        pass

    def computeBackwardPrior(self, posterior, t):
        pass

class GaussianRandomWalk(TransitionModel):
    """
    Gaussian parameter fluctuations. This model assumes that parameter changes are Gaussian-distributed. The standard
    deviation can be set individually for each model parameter.

    Args:
        name(str): custom name of the hyper-parameter sigma
        value(float, list, tuple, ndarray): standard deviation(s) of the Gaussian random walk for target parameter
        target(str): parameter name of the observation model to apply transition model to
        prior: hyper-prior distribution that may be passed as a(lambda) function, as a SymPy random variable, or
            directly as a Numpy array with probability values for each hyper-parameter value
    """

    def __init__(self, name='sigma', value=None, target=None, prior=None):
        pass

    def __str__(self):
        pass

    def computeForwardPrior(self, posterior, t):
        pass

    def computeBackwardPrior(self, posterior, t):
        pass

class AlphaStableRandomWalk(TransitionModel):
    """
    Parameter changes follow alpha-stable distribution. This model assumes that parameter changes are distributed
    according to the symmetric alpha-stable distribution. For each parameter, two hyper-parameters can be set: the
    width of the distribution (c) and the shape (alpha).

    Args:
        name1(str): custom name of the hyper-parameter c
        value1(float, list, tuple, ndarray): width(s) of the distribution (c >= 0).
        name2(str): custom name of the hyper-parameter alpha
        value2(float, list, tuple, ndarray): shape(s) of the distribution (0 < alpha <= 2).
        target(str): parameter name of the observation model to apply transition model to
        prior: list of two hyper-prior distributions, where each may be passed as a(lambda) function, as a SymPy random
            variable, or directly as a Numpy array with probability values for each hyper-parameter value
    """

    def __init__(self, name1='c', value1=None, name2='alpha', value2=None, target=None, prior=(None, None)):
        pass

    def __str__(self):
        pass

    def computeForwardPrior(self, posterior, t):
        pass

    def computeBackwardPrior(self, posterior, t):
        pass

    def createKernel(self, c, alpha, axis):
        pass

    def convolve(self, distribution):
        pass

class ChangePoint(TransitionModel):
    """
    Abrupt parameter change at a specified time step. Parameter values are allowed to change only at a single point in
    time, right after a specified time step (Hyper-parameter tChange). Note that a uniform parameter distribution is
    used at this time step to achieve this "reset" of parameter values.

    Args:
        name(str): custom name of the hyper-parameter tChange
        value(int, list, tuple, ndarray): Integer value(s) of the time step of the change point
        prior: hyper-prior distribution that may be passed as a(lambda) function, as a SymPy random variable, or
            directly as a Numpy array with probability values for each hyper-parameter value
    """

    def __init__(self, name='tChange', value=None, prior=None):
        pass

    def __str__(self):
        pass

    def computeForwardPrior(self, posterior, t):
        pass

    def computeBackwardPrior(self, posterior, t):
        pass

class Independent(TransitionModel):
    """
    Observations are treated as independent. This transition model restores the prior distribution for the parameters
    at each time step, effectively assuming independent observations.

    Note:
        Mostly used with an instance of OnlineStudy.
    """

    def __init__(self):
        pass

    def __str__(self):
        pass

    def computeForwardPrior(self, posterior, t):
        pass

    def computeBackwardPrior(self, posterior, t):
        pass

class RegimeSwitch(TransitionModel):
    """
    Small probability for a parameter jump in each time step. In case the number of change-points in a given data set
    is unknown, the regime-switching model may help to identify potential abrupt changes in parameter values. At each
    time step, all parameter values within the set boundaries are assigned a minimal probability density of being
    realized in the next time step, effectively allowing abrupt parameter changes at every time step.

    Args:
        name(str): custom name of the hyper-parameter log10pMin
        value(float, list, tuple, ndarray): Minimal probability density (log10 value) that is assigned to every
            parameter value
        prior: hyper-prior distribution that may be passed as a(lambda) function, as a SymPy random variable, or
            directly as a Numpy array with probability values for each hyper-parameter value
    """

    def __init__(self, name='log10pMin', value=None, prior=None):
        pass

    def __str__(self):
        pass

    def computeForwardPrior(self, posterior, t):
        pass

    def computeBackwardPrior(self, posterior, t):
        pass

class NotEqual(TransitionModel):
    """
    Unlikely parameter values are preferred in the next time step. Assumes an "inverse" parameter distribution at each
    new time step. The new prior is derived by substracting the posterior probability values from their maximal value
    and subsequently re-normalizing. To assure that no parameter value is set to zero probability, one may specify a
    minimal probability for all parameter values. This transition model is mostly used in instances of OnlineStudy to
    detect time step when parameter distributions change significantly.

    Args:
        name(str): custom name of the hyper-parameter log10pMin
        value(float, list, tuple, ndarray): Log10-value of the minimal probability that is set to all possible
            parameter values of the inverted parameter distribution
        prior: hyper-prior distribution that may be passed as a(lambda) function, as a SymPy random variable, or
            directly as a Numpy array with probability values for each hyper-parameter value

    Note:
        Mostly used with an instance of OnlineStudy.
    """

    def __init__(self, name='log10pMin', value=None, prior=None):
        pass

    def __str__(self):
        pass

    def computeForwardPrior(self, posterior, t):
        pass

    def computeBackwardPrior(self, posterior, t):
        pass

class Deterministic(TransitionModel):
    """
    Deterministic parameter variations. Given a function with time as the first argument and further  keyword-arguments
    as hyper-parameters, plus the name of a parameter of the observation model that is supposed to follow this function
    over time, this transition model shifts the parameter distribution accordingly. Note that these models are entirely
    deterministic, as the hyper-parameter values are entered by the user. However, the hyper-parameter distributions can
    be inferred using a Hyper-study or can be optimized using the 'optimize' method of the Study class.

    Args:
        function(function): A function that takes the time as its first argument and further takes keyword-arguments
            that correspond to the hyper-parameters of the transition model which the function defines.
        target(str): The observation model parameter that is manipulated according to the function defined above.
        prior: List of hyper-prior distributions (one for each hyper-parameter), where each may be passed as a(lambda)
            function, as a SymPy random variable, or directly as a Numpy array with probability values for each
            hyper-parameter value

    Example:
    ::
        def quadratic(t, a=0, b=0):
            return a*(t**2) + b*t

        S = bl.Study()
        ...
        S.setObservationModel(bl.om.WhiteNoise('std', bl.oint(0, 3, 1000)))
        S.setTransitionModel(bl.tm.Deterministic(quadratic, target='signal'))
    """

    def __init__(self, function=None, target=None, prior=None):
        pass

    def __str__(self):
        pass

    def computeForwardPrior(self, posterior, t):
        pass

    def computeBackwardPrior(self, posterior, t):
        pass

class CombinedTransitionModel(TransitionModel):
    """
    Different models act at the same time. This class allows to combine different transition models to be
    able to explore more complex parameter dynamics. All sub-models are passed to this class as arguments on
    initialization. Note that a different order of the sub-models can result in different parameter dynamics.

    Args:
        *args: Sequence of transition models
    """

    def __init__(self, *args):
        pass

    def __str__(self):
        pass

    def computeForwardPrior(self, posterior, t):
        pass

    def computeBackwardPrior(self, posterior, t):
        pass

class SerialTransitionModel(TransitionModel):
    """
    Different models act at different time steps. To model fundamental changes in parameter dynamics, different
    transition models can be serially coupled. Depending on the time step, a corresponding sub-model is chosen to
    compute the new prior distribution from the posterior distribution. If a break-point lies in between two transition
    models, the parameter values do not change abruptly at the time step of the break-point, whereas a change-point not
    only changes the transition model, but also allows the parameters to change (the parameter distribution is re-set to
    the prior distribution).

    Args:
        *args: Sequence of transition models and break-points/change-points (for n models, n-1
            break-points/change-points have to be provided)

    Example:
    ::
        T = bl.tm.SerialTransitionModel(bl.tm.Static(),
                                        bl.tm.BreakPoint('t_1', 50),
                                        bl.tm.RegimeSwitch('log10pMin', -7),
                                        bl.tm.BreakPoint('t_2', 100),
                                        bl.tm.GaussianRandomWalk('sigma', 0.2, target='x'))

    In this example, parameters are assumed to be constant until 't_1' (time step 50), followed by a regime-switching-
    process until 't_2' (time step 100). Finally, we assume Gaussian parameter fluctuations for parameter 'x' until the
    last time step. Note that models and time steps do not necessarily have to be passed in an alternating way.
    """

    def __init__(self, *args):
        pass

    def __str__(self):
        pass

    def computeForwardPrior(self, posterior, t):
        pass

    def computeBackwardPrior(self, posterior, t):
        pass

    def _forwardChangePointCheck(self, posterior, t):
        pass

    def _backwardChangePointCheck(self, posterior, t):
        pass

class BreakPoint(TransitionModel):
    """
    Break-point. This class can only be used to specify break-point within a SerialTransitionModel instance.

    Args:
        name(str): custom name of the hyper-parameter tBreak
        value(int, list, tuple, ndarray): Value(s) of the time step(s) of the break point
        prior: hyper-prior distribution that may be passed as a(lambda) function, as a SymPy random variable, or
            directly as a Numpy array with probability values for each hyper-parameter value
    """

    def __init__(self, name='tBreak', value=None, prior=None):
        pass

    def __str__(self):
        pass

class BivariateRandomWalk(TransitionModel):
    """
    Correlated Gaussian parameter fluctuations. This model assumes that parameter changes follow a bivariate Gaussian
    distribution.
    """

    def __init__(self, name1='sigma1', value1=None, name2='sigma2', value2=None, name3='rho', value3=None, prior=(None, None, None)):
        pass

    def __str__(self):
        pass

    def computeForwardPrior(self, posterior, t):
        pass

    def computeBackwardPrior(self, posterior, t):
        pass

    @staticmethod
    def createKernel(sigma1, sigma2, rho):
        pass
