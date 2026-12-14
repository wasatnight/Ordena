"""StreamVox's Violeta Liquida design language, adapted to Qt Widgets."""
from pathlib import Path
from PySide6.QtGui import QColor, QPalette, QFontDatabase
from PySide6.QtWidgets import QApplication

ASSETS = Path(__file__).resolve().parent / 'assets'
DARK = dict(background='#0b0a0e', text='#fcf2ff', muted='#e0d4e8', accent='#f995d2', ink='#260f30',
    selection='#533448', surface='#28232f', field='#17141d', disabled='#a597af', edge='rgba(229,206,255,43)',
    glass='rgba(45,39,54,217)', glass_end='rgba(23,20,29,232)', highlight='rgba(243,220,255,21)', row='rgba(236,224,255,9)',
    button='rgba(236,224,255,12)', hover='rgba(249,149,210,28)', primary_end='#f09bd9',
    tooltip='#211c29', progress='#f09bd9')
LIGHT = dict(background='#f3edf7', text='#261b2e', muted='#5d486b', accent='#8a286f', ink='#fff3fc',
    selection='#ead2e5', surface='#fbf6ff', field='#fffbff', disabled='#837289', edge='rgba(94,63,113,58)',
    glass='rgba(255,249,255,220)', glass_end='rgba(244,231,248,220)', highlight='rgba(255,255,255,160)', row='rgba(108,65,131,8)',
    button='rgba(255,255,255,110)', hover='rgba(138,40,111,17)', primary_end='#782461',
    tooltip='#fff9ff', progress='#8a286f')
BACKGROUND, ACCENT, MUTED, SELECTION = (DARK[k] for k in ('background','text','muted','selection'))

def colors(appearance='dark'):
    return LIGHT if appearance == 'light' else DARK

def asset(name, appearance='dark'):
    variant = ASSETS / ('light-' + name) if appearance == 'light' else ASSETS / name
    return variant if variant.exists() else ASSETS / name

def configure_app(appearance='dark'):
    app = QApplication.instance()
    if not app:
        return
    if not app.property('ordena_fonts'):
        for name in ('barlow-400.ttf', 'barlow-700.ttf', 'barlow-condensed-700.ttf'):
            QFontDatabase.addApplicationFont(str(ASSETS / name))
        app.setStyle('Fusion'); app.setProperty('ordena_fonts', True)
    c = colors(appearance); palette = QPalette()
    for role,key in [(QPalette.Window,'surface'),(QPalette.WindowText,'text'),(QPalette.Base,'field'),
            (QPalette.AlternateBase,'surface'),(QPalette.Text,'text'),(QPalette.Button,'surface'),
            (QPalette.ButtonText,'text'),(QPalette.Highlight,'selection'),(QPalette.HighlightedText,'text'),
            (QPalette.ToolTipBase,'tooltip'),(QPalette.ToolTipText,'text'),(QPalette.PlaceholderText,'muted'),
            (QPalette.Link,'accent'),(QPalette.LinkVisited,'accent')]:
        palette.setColor(role,QColor(c[key]))
    for role in (QPalette.WindowText,QPalette.Text,QPalette.ButtonText):
        palette.setColor(QPalette.Disabled,role,QColor(c['disabled']))
    app.setPalette(palette); app.setProperty('ordena_theme', appearance)


def stylesheet(appearance='dark'):
    c = colors(appearance)
    css = '''
QWidget { color: @text@; font-family: 'Barlow'; font-size: 10pt; background: transparent; }
QMainWindow { background: @background@; }
QDialog, QMessageBox { background: @surface@; }
QFrame#shell, QFrame#rail { background: qlineargradient(x1:0,y1:0,x2:1,y2:1,stop:0 @glass@,stop:1 @glass_end@); border: 1px solid @edge@; border-radius: 20px; }
QLabel#brand { font-family: 'Barlow Condensed'; font-size: 38pt; font-weight: 700; color: @text@; }
QLabel#subtitle { font-family: 'Barlow Condensed'; font-size: 12pt; font-weight: 700; color: @muted@; }
QLabel#sectionTitle { font-family: 'Barlow Condensed'; font-size: 17pt; font-weight: 700; }
QLabel#railBrand { font-size: 14pt; font-weight: 600; }
QLabel#railNote, QLabel#eyebrow, QLabel#status { color: @muted@; font-size: 9pt; }
QLabel#path { background: @button@; border: 1px solid @edge@; border-radius: 12px; padding: 18px; font-size: 10pt; }
QLabel#summary { color: @muted@; padding: 8px 0; font-size: 10pt; }
QLabel#emptyTitle { font-family: 'Barlow Condensed'; font-size: 26pt; font-weight: 700; }
QLabel#emptyBody { color: @muted@; font-size: 10pt; }
QPushButton, QComboBox { background: @button@; border: 1px solid @edge@; border-radius: 20px; padding: 10px 14px; min-height: 18px; font-size: 9pt; }
QPushButton:hover, QComboBox:hover { background: @hover@; border-color: @accent@; }
QPushButton:pressed { background: @selection@; }
QPushButton:focus, QComboBox:focus { border: 2px solid @accent@; padding: 9px 13px; }
QPushButton:disabled, QComboBox:disabled { color: @disabled@; background: @button@; border-color: @edge@; }
QPushButton#primary { border-radius: 20px; background: qlineargradient(x1:0,y1:0,x2:1,y2:1,stop:0 @accent@,stop:1 @primary_end@); color: @ink@; font-weight: 600; padding: 11px 24px; border: 1px solid @accent@; }
QPushButton#primary:hover { background: @accent@; }
QPushButton#primary:disabled { background: @button@; color: @disabled@; border-color: @edge@; }
QPushButton#help, QPushButton#themeToggle { padding: 0; border-radius: 19px; min-height: 36px; max-height: 36px; min-width: 36px; max-width: 36px; font-weight: 600; }
QPushButton#themeToggle:focus, QPushButton#help:focus { padding: 0; border: 2px solid @accent@; }
QComboBox { border-radius: 12px; padding: 8px 27px 8px 12px; }
QComboBox:focus { padding: 7px 26px 7px 11px; }
QComboBox::drop-down { subcontrol-origin: padding; subcontrol-position: top right; width: 24px; border: none; }
QComboBox::down-arrow { image: url(@chevron@); width: 14px; height: 14px; }
QComboBox QAbstractItemView { background: @tooltip@; color: @text@; border: 1px solid @edge@; selection-background-color: @selection@; selection-color: @text@; outline: 0; padding: 5px; }
QComboBox QAbstractItemView::item { min-height: 28px; padding: 6px 10px; }
QTableWidget { background: @button@; alternate-background-color: @row@; border: 1px solid @edge@; border-radius: 16px; gridline-color: @edge@; }
QTableWidget::item { padding: 8px; border-bottom: 1px solid @edge@; }
QTableWidget::item:hover { background: @hover@; }
QTableWidget::item:selected { background: @selection@; color: @text@; }
QHeaderView::section { background: @field@; color: @muted@; padding: 12px 8px; border: 0; font-size: 9pt; font-weight: 600; }
QTableCornerButton::section { background: @field@; border: 0; }
QProgressBar { background: @button@; border: 0; border-radius: 3px; height: 5px; max-height: 5px; }
QProgressBar::chunk { background: @progress@; border-radius: 3px; }
QTextEdit, QTextBrowser, QLineEdit { background: @field@; color: @text@; border: 1px solid @edge@; border-radius: 10px; padding: 10px; selection-background-color: @selection@; selection-color: @text@; }
QLineEdit:focus, QTextEdit:focus, QTextBrowser:focus { border: 2px solid @accent@; }
QScrollArea { border: 0; background: transparent; }
QCheckBox { spacing: 9px; padding: 10px 5px; border: 1px solid transparent; border-radius: 10px; font-size: 10pt; }
QCheckBox:hover { background: @hover@; border: 1px solid @edge@; }
QCheckBox:focus { background: @button@; border: 1px solid @accent@; }
QCheckBox:checked, QCheckBox:indeterminate { background: @button@; }
QCheckBox::indicator { width: 20px; height: 20px; }
QCheckBox::indicator:unchecked, QCheckBox::indicator:disabled { image: url(@check_off@); }
QCheckBox::indicator:checked { image: url(@check_on@); }
QCheckBox::indicator:indeterminate { image: url(@check_mixed@); }
QCheckBox:disabled { color: @disabled@; }
QScrollBar:vertical { background: transparent; width: 10px; margin: 0; }
QScrollBar::handle:vertical { background: @selection@; border-radius: 4px; min-height: 28px; margin: 2px; }
QScrollBar::handle:vertical:hover { background: @progress@; }
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }
QScrollBar:horizontal { background: transparent; height: 10px; margin: 0; }
QScrollBar::handle:horizontal { background: @selection@; min-width: 28px; border-radius: 4px; margin: 2px; }
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal { width: 0; }
QScrollBar::add-page, QScrollBar::sub-page { background: transparent; }
QToolTip { background: @tooltip@; color: @text@; border: 1px solid @edge@; padding: 6px; }
'''
    for key,value in c.items(): css=css.replace('@'+key+'@',value)
    for key,name in [('chevron','chevron.svg'),('check_off','check-off.svg'),('check_on','check-on.svg'),('check_mixed','check-mixed.svg')]:
        css=css.replace('@'+key+'@',asset(name,appearance).as_posix())
    return css

STYLE = stylesheet()
