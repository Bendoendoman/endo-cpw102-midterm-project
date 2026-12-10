import os
import pytest
from birthdayTracker import TextWindow
from PySide6.QtCore import Qt
# import fileManager



testFiles = os.path.join(os.path.dirname(__file__), "C:\College Coursework\College Quarter Coding In Py\Projects\endo-cpw102-midterm-project\Birthday\classes\\unitTests")
testFileNames = [
    name for name in os.listdir(testFiles)
    if os.path.isfile(
        os.path.join(testFiles, name)
    )
]
# r = fileManager.FileManager(testFiles, "r")

testFileName = testFileNames[0]

@pytest.fixture

def testWindow(qtbot):
    widget = TextWindow(testFileName,"testWindow")
    qtbot.addWidget(widget)
    return widget

def test_TextWindowButtons(testWindow):
    # with r as testFileName:
    #     text = testFileName.read()
    assert testWindow.editButton.text() == "Click to Edit"
    # assert testWindow.textBox.setText(text) == "Test"
