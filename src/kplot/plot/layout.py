import matplotlib.pyplot as plt

from typing import NamedTuple
from matplotlib.axes import Axes


class ProjectionAxes(NamedTuple):
    Main: Axes
    Top: Axes
    Right: Axes
    Colorbar: Axes | None = None


class ResidualAxes(NamedTuple):
    Main: Axes
    Residual: Axes
    
def Projection(ratio=3, figsize=None, **kwargs):

    Fig = plt.figure(figsize=figsize, **kwargs)

    Grid = Fig.add_gridspec(
        2, 2,
        width_ratios=(ratio, 1),
        height_ratios=(1, ratio),
        hspace=0.05,
        wspace=0.05
    )

    AxMain = Fig.add_subplot(Grid[1, 0])
    AxTop = Fig.add_subplot(Grid[0, 0], sharex=AxMain)
    AxRight = Fig.add_subplot(Grid[1, 1], sharey=AxMain)

    AxTop.tick_params(labelbottom=False)
    AxRight.tick_params(labelleft=False)

    return Fig, ProjectionAxes(AxMain, AxTop, AxRight)


def Residual(ratio=3, figsize=None, **kwargs):

    Fig, Axs = plt.subplots(
        2, 1,
        sharex=True,
        figsize=figsize,
        gridspec_kw={
            "height_ratios": (ratio, 1),
            "hspace": 0.05
        },
        **kwargs
    )

    return Fig, ResidualAxes(*Axs)