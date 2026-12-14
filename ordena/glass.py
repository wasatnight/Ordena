"""Native painted ambient light; glass panels remain ordinary Qt controls."""
from PySide6.QtCore import Qt, QRectF
from PySide6.QtGui import QPainter, QColor, QRadialGradient, QLinearGradient
from PySide6.QtWidgets import QWidget

class AmbientCanvas(QWidget):
    def __init__(self,parent=None):
        super().__init__(parent);self.appearance='dark'
    def paintEvent(self,event):
        p=QPainter(self);p.setRenderHint(QPainter.Antialiasing)
        light=self.appearance=='light';p.fillRect(self.rect(),QColor('#f3edf7' if light else '#0b0a0e'))
        for x,y,r,color in [(.02,.02,.95,'#ead1ec' if light else '#35213e'),(.97,.03,.85,'#e2d5f5' if light else '#2d1d36')]:
            g=QRadialGradient(self.width()*x,self.height()*y,self.width()*r)
            g.setColorAt(0,QColor(color));end=QColor(color);end.setAlpha(0);g.setColorAt(1,end);p.fillRect(self.rect(),g)
        p.end()
