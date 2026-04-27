"""
In bayesloop, each new data study is handled by an instance of a ``Study``-class. In this way, all data, the inference
results and the appropriate post-processing routines are stored in one object that can be accessed conveniently or
stored in a file. Apart from the basic ``Study`` class, there exist a number of specialized classes that extend the
basic fit method, for example to infer the full distribution of hyper-parameters or to apply model selection to on-line
data streams.
"""
from __future__ import division, print_function
try:
    import string
    import numpy as np
    import matplotlib.pyplot as plt
    from scipy.optimize import minimize
    from scipy.special import factorial, logsumexp
    from scipy.special import beta as beta_func
    import sympy.abc as abc
    from sympy import symbols
    from sympy import lambdify
    from sympy.stats import density
    import sympy.stats
    from copy import copy, deepcopy
    from collections import OrderedDict
    from collections.abc import Iterable
    from tqdm.auto import tqdm
    from .helper import assignNestedItem, recursiveIndex, flatten, createColormap, oint, cint, freeSymbols
    from .preprocessing import movingWindow
    from .observationModels import ObservationModel
    from .transitionModels import TransitionModel, CombinedTransitionModel, SerialTransitionModel
    from .exceptions import ConfigurationError, PostProcessingError
    from .parser import Parser
except Exception:
    pass
try:
    from inspect import getargspec
except ImportError:
    from inspect import getfullargspec as getargspec

class Study(object):
    """
    Fits with fixed hyper-parameters and hyper-parameter optimization. This class implements a
    forward-backward-algorithm for analyzing time series data using hierarchical models. For efficient computation,
    all parameter distributions are discretized on a parameter grid.
    """

    def __init__(self, silent=False):
        pass

    @property
    def log10Evidence(self):
        pass

    def loadExampleData(self, silent=False):
        pass

    def loadData(self, array, timestamps=None, silent=False):
        pass

    def load(self, array, timestamps=None, silent=False):
        pass

    def setObservationModel(self, L, silent=False):
        pass

    def setOM(self, L, silent=False):
        pass

    def _computePrior(self, silent=False):
        pass

    def setTransitionModel(self, T, silent=False):
        pass

    def setTM(self, T, silent=False):
        pass

    def set(self, *args, **kwargs):
        pass

    def fit(self, forwardOnly=False, evidenceOnly=False, silent=False):
        pass

    def optimize(self, parameterList=[], forwardOnly=False, **kwargs):
        pass

    def _optimizationStep(self, x):
        pass

    def simulate(self, x, t=None, density=False):
        pass

    def eval(self, query, t=None, silent=False):
        pass

    def _unpackHyperParameters(self, transitionModel, values=False):
        pass

    def _unpackAllHyperParameters(self, values=True):
        pass

    def _unpackSelectedHyperParameters(self):
        pass

    def _setAllHyperParameters(self, x):
        pass

    def _setSelectedHyperParameters(self, x):
        pass

    def _unpackChangepointNames(self, transitionModel):
        pass

    def _unpackBreakpointNames(self, transitionModel):
        pass

    def _getHyperParameterIndex(self, transitionModel, name):
        pass

    def getHyperParameterValue(self, name):
        pass

    def getParameterMeanValues(self, name):
        pass

    def getParameterDistribution(self, t, name, plot=False, density=True, **kwargs):
        pass

    def getPD(self, t, name, plot=False, density=True, **kwargs):
        pass

    def getParameterDistributions(self, name, plot=False, density=True, **kwargs):
        pass

    def getPDs(self, name, plot=False, density=True, **kwargs):
        pass

    def plotParameterEvolution(self, name, color='b', gamma=0.5, **kwargs):
        pass

    def plot(self, name, **kwargs):
        pass

    def _checkConsistency(self):
        pass

class HyperStudy(Study):
    """
    Infers hyper-parameter distributions. This class serves as an extension to the basic Study class and allows to
    compute the distribution of hyper-parameters of a given transition model. For further information, see the
    documentation of the fit-method of this class.
    """

    def __init__(self, silent=False):
        pass

    def _createHyperGrid(self, silent=False):
        pass

    def fit(self, forwardOnly=False, evidenceOnly=False, silent=False, nJobs=1, customHyperGrid=False):
        pass

    def _parallelFit(self, idx, nJobs, forwardOnly, evidenceOnly, silent):
        pass

    def optimize(self, *args, **kwargs):
        pass

    def _unpackHyperPriors(self, transitionModel):
        pass

    def _unpackAllHyperPriors(self):
        pass

    def getHyperParameterDistribution(self, name, plot=False, **kwargs):
        pass

    def getHPD(self, name, plot=False, **kwargs):
        pass

    def getJointHyperParameterDistribution(self, names, plot=False, figure=None, subplot=111, **kwargs):
        pass

    def getJHPD(self, names, plot=False, figure=None, subplot=111, **kwargs):
        pass

    def plot(self, name, **kwargs):
        pass

class ChangepointStudy(HyperStudy):
    """
    Infers change-points and structural breaks. This class builds on the HyperStudy-class and the change-point
    transition model to perform a series of analyses with varying change point times. It subsequently computes the
    average model from all possible change points and creates a probability distribution of change point times. It
    supports any number of change-points and arbitarily combined models.
    """

    def __init__(self, silent=False):
        pass

    def fit(self, forwardOnly=False, evidenceOnly=False, silent=False, nJobs=1):
        pass

    def _unpackSerialTransitionModels(self, transitionModel):
        pass

    def getDurationDistribution(self, names, plot=False, **kwargs):
        pass

    def getDD(self, names, plot=False, **kwargs):
        pass

class OnlineStudy(HyperStudy):
    """
    Enables model selection for online data streams. This class builds on the Study-class and features a step-method
    to include new data points in the study as they arrive from a data stream. This online-analysis is performed in an
    forward-only way, resulting in filtering-distributions only. In contrast to a normal study, however, one can add
    multiple transition models to account for different types of parameter dynamics (similar to a Hyper study). The
    Online study then computes the probability distribution over all transition models for each new data point (or all
    past data points), enabling real-time model selection.

    Args:
        storeHistory(bool): If true, posterior distributions and their mean values, as well as hyper-posterior
            distributions are stored for all time steps.
    """

    def __init__(self, storeHistory=False, silent=False):
        pass

    def addTransitionModel(self, name, transitionModel):
        pass

    def addTM(self, name, transitionModel):
        pass

    def add(self, name, transitionModel):
        pass

    def setTransitionModelPrior(self, transitionModelPrior, silent=False):
        pass

    def step(self, dataPoint):
        pass

    def fit(self, *args, **kwargs):
        pass

    def getParameterDistribution(self, t, name, plot=False, density=True, **kwargs):
        pass

    def getPD(self, t, name, plot=False, density=True, **kwargs):
        pass

    def getCurrentParameterDistribution(self, name, plot=False, density=True, **kwargs):
        pass

    def getCPD(self, name, plot=False, density=True, **kwargs):
        pass

    def getParameterDistributions(self, name, plot=False, density=True, **kwargs):
        pass

    def getPDs(self, name, plot=False, density=True, **kwargs):
        pass

    def plotParameterEvolution(self, name, color='b', gamma=0.5, **kwargs):
        pass

    def getCurrentTransitionModelDistribution(self, local=False):
        pass

    def getCTMD(self, local=False):
        pass

    def getCurrentTransitionModelProbability(self, transitionModel, local=False):
        pass

    def getCTMP(self, transitionModel, local=False):
        pass

    def getTransitionModelDistributions(self, local=False):
        pass

    def getTransitionModelProbabilities(self, transitionModel, local=False):
        pass

    def getTMPs(self, transitionModel, local=False):
        pass

    def getCurrentParameterMeanValue(self, name):
        pass

    def getParameterMeanValue(self, t, name):
        pass

    def getParameterMeanValues(self, name):
        pass

    def getHyperParameterMeanValue(self, t, name):
        pass

    def getHyperParameterMeanValues(self, name):
        pass

    def getHyperParameterDistribution(self, t, name, plot=False, **kwargs):
        pass

    def getHPD(self, t, name, plot=False, **kwargs):
        pass

    def getCurrentHyperParameterDistribution(self, name, plot=False, **kwargs):
        pass

    def getCHPD(self, name, plot=False, **kwargs):
        pass

    def getHyperParameterDistributions(self, name):
        pass

    def getHPDs(self, name):
        pass

    def plotHyperParameterEvolution(self, name, color='b', gamma=0.5, **kwargs):
        pass

    def getJointHyperParameterDistribution(self, names, plot=False, figure=None, subplot=111, **kwargs):
        pass

    def plot(self, name, **kwargs):
        pass
