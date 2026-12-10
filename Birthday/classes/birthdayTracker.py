import os
import sys

import fileManager
from PySide6.QtWidgets import (
    QApplication,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
    QInputDialog,
    QMessageBox
)

#grabs the friends directory and makes a list named after it then. Also put it up here so it is in scope for the other text class. 
#Also, I just realized you can make files with more than one class file. Java != python yo
friends = os.path.join(os.path.dirname(__file__), "C:\College Coursework\College Quarter Coding In Py\Projects\endo-cpw102-midterm-project\Birthday\Friends")
filenames = [
    name for name in os.listdir(friends)
    if os.path.isfile(
        os.path.join(friends, name)
    )
]


class TextWindow(QWidget):
    def __init__(self, filename, text):
        super().__init__()
        
            
        self.setWindowTitle(filename)
        self.resize(500, 400)

        layout = QVBoxLayout(self)
        self.editButton = QPushButton("Click to Edit")
        self.textEditorWindows = []
        
        self.textBox = QTextEdit(self)
        self.textBox.setPlainText(text)
        self.textBox.setReadOnly(True)
        self.editButton.clicked.connect(lambda checked = False, name = filename: self.buttonClicked(name))
    
        layout.addWidget(self.textBox)
        layout.addWidget(self.editButton)
    def buttonClicked(self, filename):
            
        textEditorWindow = textEditor(
            filename, self.textBox.toPlainText(), self
        )
        textEditorWindow.show()
        self.textEditorWindows.append(textEditorWindow)
        
class textEditor(QWidget):
    def __init__(self, filename, text, textWindow):
        super().__init__()
        self.textWindow = textWindow
        
        self.setWindowTitle(filename)
        self.resize(500,400)
        layout = QVBoxLayout(self)
        
        self.textBox = QTextEdit(self)
        self.textBox.setPlainText(text)
        self.textBox.textChanged.connect(lambda name = filename: self.textEdited(name))
        
        layout.addWidget(self.textBox)
        
    def textEdited(self, filename):
        tempText = self.textBox.toPlainText()
        self.textWindow.textBox.setPlainText(tempText)
        filePath = os.path.join(friends, filename)
        r = fileManager.FileManager(filePath, "r+")
        
        try:
            with r as friendFile:
                friendFile.write(tempText)
                friendFile.truncate()
        except (OSError, UnicodeDecodeError) as error:
            tempText = f"Could not open {filename}:\n{error}"
        
class Window(QWidget):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("BIRTHDAYS")
        self.textWindows = []

        self.widgetLayout = QHBoxLayout(self)

        self.Frame = QGroupBox()  
        self.FrameVerticalLayout = QVBoxLayout(self.Frame)
    
        self.addFriend = QPushButton("Add A New Friend")
        self.addFriend.clicked.connect(lambda checked = False, name = "tempFile",: self.buttonClicked(name, "NewFile"))

        self.FrameVerticalLayout.addWidget(self.addFriend)
        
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

        self.FrameVerticalLayout.addWidget(self.ListWidget)
        self.widgetLayout.addWidget(self.Frame)



        # for each file, makes a button for that file
        for i, filename in enumerate(filenames):
            self.addFriendToList(filename, str(i))
        self.newFile = QPushButton("New File")

    def addFriendToList(self, filename, objectName=None):
        item = QListWidgetItem()
        item_widget = QWidget()
        item_layout = QHBoxLayout(item_widget)

        line_text = QLabel(filename)
        line_push_button = QPushButton("View/Edit")
        if objectName is not None:
            line_push_button.setObjectName(objectName)
        line_push_button.clicked.connect(
            lambda checked=False, name=filename: self.buttonClicked(name, "Main")
        )

        item_layout.addWidget(line_text)
        item_layout.addWidget(line_push_button)
        item.setSizeHint(item_widget.sizeHint())
        self.ListWidget.addItem(item)
        self.ListWidget.setItemWidget(item, item_widget)
        
    def buttonClicked(self, filename, buttonType):
        match buttonType:
            case "Main":
                filePath = os.path.join(friends, filename)
                r = fileManager.FileManager(filePath, "r")
                w = fileManager.FileManager(filePath, "w")
                a = fileManager.FileManager(filePath, "a")
                
                #uses os to grab filepath
                try:
                    with r as friendFile:
                        text = friendFile.read()
                        
                except (OSError, UnicodeDecodeError) as error:
                    text = f"Could not open {filename}:\n{error}"
                    
                textWindow = TextWindow(filename, text)
                textWindow.show()
                self.textWindows.append(textWindow)
            case "NewFile":
                filename, accepted = QInputDialog.getText(self, "New Friend", "Friend Name:")
                filename = filename.strip()

                if not accepted or not filename:
                    return

                if (
                    os.path.basename(filename) != filename
                    or filename in {".", ".."}
                ):
                    QMessageBox.warning(self, "Invalid name", "Enter a file name, not a path.")
                    return

                file_path = os.path.join(friends, filename)

                try:
                    with open(file_path, "x", encoding = "utf-8"):
                        pass
                except FileExistsError:
                    QMessageBox.warning(self, "Already exists", "A file with that name already exists.")
                    return
                except OSError as error:
                    QMessageBox.critical(self, "Could not create file", str(error))
                    return
                filenames.append(filename)
                self.addFriendToList(filename, str(self.ListWidget.count()))

                


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Window()
    window.show()
    window.showMaximized()
    sys.exit(app.exec_())