import sys
from PySide6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QVBoxLayout,
    QGroupBox,
    QListWidget,
    QWidget,
    QListWidgetItem,
    QLabel,
    QPushButton
)
import os


class Window(QWidget):
    def __init__(self):
        super().__init__()
        

        
        self.setWindowTitle("List Item with button")

        self.centralwidgetHorizontalLayout = QHBoxLayout(self)

        self.Frame = QGroupBox()  
        self.FrameHorizontalLayout = QHBoxLayout(self.Frame)

        self.ListWidget = QListWidget(self.Frame)
        self.ListWidget.setSpacing(11)
        self.ListWidget.setStyleSheet( 
            "QListWidget { background: palette(window); border: none;}"
            "QListWidget::item {"
                "border-style: solid;" 
                "border-width: 1px;" 
                "border-color: black;"
                "margin-right: 30px;"
            "}"
            "QListWidget::item:hover {"
                "border-color: red;"
            "}")

        self.FrameHorizontalLayout.addWidget(self.ListWidget)
        self.centralwidgetHorizontalLayout.addWidget(self.Frame)



        for i in range(13):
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
        ...

    def clicked(self):
        sender = self.sender()
        push_button = self.findChild(QPushButton, sender.objectName())
        print(f'click: {push_button.objectName()}')

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Window()
    window.show()
    window.showMaximized()
    sys.exit(app.exec_())