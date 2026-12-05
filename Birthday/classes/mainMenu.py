import sys
from PySide6.QtWidgets import (
    QApplication, 
    QMainWindow, 
    QPushButton, 
    QTextEdit, 
    QLineEdit,
    QLabel,
    QVBoxLayout,
    QWidget,
    QListWidgetItem,
    QHBoxLayout,
    QListWidget)

fileNameList = []

class MainWindow(QMainWindow):
    #i stole this idea from stackoverflow bc i didn't understand how button worked yet
    
    def __init__(self, tempList):
        fileNameList = tempList
        
        super().__init__()
        

        
        
        self.setWindowTitle("Main Menu")
        self.resize(300,300)
        
        mainWidget = QWidget()
        
        self.line_edit = QLineEdit(parent=self)
        
        button = QPushButton("Hey")
        button.setCheckable(True)
        button.clicked.connect(self.the_button_was_clicked)
        
        self.label = QLabel(parent=self)
        self.line_edit.textEdited.connect(self.update_label)
        
        """ these connections are just like godot yo """
        

    
        layout = QVBoxLayout(self)
        
        layout.addWidget(self.label)
        layout.addWidget(self.line_edit)
        
        mainWidget.setLayout(layout)
        self.setCentralWidget(mainWidget)
        layout.addWidget(button)
        
        self.setLayout(layout)
        
        for i in range(len(tempList)):
            
            item = QListWidgetItem()
            item_widget = QWidget()
            line_text = QLabel("I love PyQt!")
            line_push_button = QPushButton("Push Me")
            line_push_button.setObjectName(str(i))
            line_push_button.clicked.connect(self.clicked)
            item_layout = QHBoxLayout()
            item_layout.addWidget(line_text)
            item_layout.addWidget(line_push_button)
            item_widget.setLayout(item_layout)
            item.setSizeHint(item_widget.sizeHint())
            self.ListWidget.addItem(item)
            self.ListWidget.setItemWidget(item, item_widget)
            
    def the_button_was_clicked(self):
        self.label.setText(self.line_edit.text())
        print(self.line_edit.text())
        
    def clicked(self):
        print("THIS SHOULD WORK")
        
    def update_label(self):
        self.label.setText(self.line_edit.text())

app = QApplication()

window = MainWindow(fileNameList)
window.show()

app.exec()
