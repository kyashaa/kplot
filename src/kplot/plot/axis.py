import matplotlib.pyplot as plt

from matplotlib.axes import Axes

class Axis:
    def __init__(self, axis):
        self._Axis = axis

    def SetLabel(self, label, **kwargs):
        return self._Axis.set_label_text(label, **kwargs)

    def GetLabel(self):
        return self._Axis.get_label_text()

    def GetAxis(self):
        return self._Axis
    
