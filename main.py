from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QHBoxLayout, QVBoxLayout, QPushButton, QLabel, QListWidget, QFileDialog, QFormLayout
import os
from PIL import Image, ImageFilter
from PyQt5.QtGui import QPixmap

app = QApplication([])
window = QWidget()
window.resize(800,500)
window.setWindowTitle('Easy Editor')
window.show()

#Создание виджетов
btn_files = QPushButton('Папка')
list_files = QListWidget()
text_image = QLabel('Картинка')

#Создание кнопок
btn_left = QPushButton('Лево')
btn_right = QPushButton('Право')
btn_mirror = QPushButton('Зеркало')
btn_sharp = QPushButton('Резкость')
btn_BW = QPushButton('Ч/Б')
btn_save = QPushButton('Сохранить')
btn_reset = QPushButton('Сбросить фильтры')

#Создание и наполнение лейаутов
lh1 = QHBoxLayout()
lh2 = QHBoxLayout()
lv1 = QVBoxLayout()
lv2 = QVBoxLayout()

lv1.addWidget(btn_files)
lv1.addWidget(list_files)

lh2.addWidget(btn_left)
lh2.addWidget(btn_right)
lh2.addWidget(btn_mirror)
lh2.addWidget(btn_sharp)
lh2.addWidget(btn_BW)
lh2.addWidget(btn_save)
lh2.addWidget(btn_reset)


lv2.addWidget(text_image)
lv2.addLayout(lh2)

lh1.addLayout(lv1, 20)

lh1.addLayout(lv2, 80)

window.setLayout(lh1)

#Обработка нажатия на кнопку "Папка"
workdir = '' #Путь до папки с изображениями

def chooseWorkdir():
    global workdir #Обращаемся к глобальной переменной
    workdir = QFileDialog.getExistingDirectory() #Выбираем папку и получаем путь к файлу
    print(workdir)

def filter(files, extensions):
    result = [] #Список подходящих файлов
    for filename in files:
        for extension in extensions:
            if filename.endswith(extension):
                result.append(filename)
    return result



def showFilenameList():
    extensions = ['.png','.jpeg','.jpg','.gif']
    chooseWorkdir()

    filenames = filter(os.listdir(workdir),extensions)
    list_files.clear()
    for filename in filenames:
        list_files.addItem(filename)

class ImageProcessor():
    def __init__(self):
        self.image = None
        self.dir = None
        self.filename = None
        self.originalImage = None
        self.save_dir = 'Modified/'
    
    #Загружает и сохраняет изображение
    def loadImage(self, filename):
        self.filename = filename
        image_path = os.path.join(workdir, filename)
        self.image = Image.open(image_path)
        self.originalImage = self.image.copy()

    def show_image(self,path):
        pixmapimage = QPixmap(path)
        label_width , lable_height = text_image.width(), text_image.height()
        scaled_pixmap = pixmapimage.scaled(label_width,lable_height, Qt.KeepAspectRatio)
        text_image.setPixmap(scaled_pixmap)
        text_image.setVisible(True)


    def saveImage(self):
        image_path = os.path.join(workdir, self.save_dir)
        if not(os.path.exists(image_path) or os.path.isdir(image_path)):
            os.mkdir(image_path)
        image_name = os.path.join(image_path,self.filename)
        self.image.save(image_name)
            
    def do_bw(self):
        self.image = self.image.convert('L')
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.show_image(image_path)

    def do_rt(self):
        self.image = self.image.transpose(Image.ROTATE_270)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.show_image(image_path)
    
    def do_lt(self):
        self.image = self.image.transpose(Image.ROTATE_90)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.show_image(image_path)
    
    def do_mr(self):
        self.image = self.image.transpose(Image.ROTATE_180)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.show_image(image_path)

    def do_sharpen(self):
        self.image = self.image.filter(ImageFilter.SHARPEN)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.show_image(image_path)

    def resetImage(self):
        if self.originalImage is None:
            return
        self.image = self.originalImage.copy()
        image_path = os.path.join(workdir, self.filename)
        self.show_image(image_path)



    


def showChosenImage():
    #currentRow - возвращает индекс текущей выбранной строки в списке
    if list_files.currentRow() >= 0:
        filename = list_files.currentItem().text()
        workimage.loadImage(filename)
        image_path = os.path.join(workdir,workimage.filename)
        workimage.show_image(image_path)

workimage = ImageProcessor()
#currentRowChanged - сигнал, который испускается каждый раз, когда пользователь выбирает другую строку в списке
list_files.currentRowChanged.connect(showChosenImage)



        



btn_files.clicked.connect(showFilenameList)
btn_BW.clicked.connect(workimage.do_bw)
btn_save.clicked.connect(workimage.saveImage)
btn_right.clicked.connect(workimage.do_rt)
btn_left.clicked.connect(workimage.do_lt)
btn_mirror.clicked.connect(workimage.do_mr)
btn_sharp.clicked.connect(workimage.do_sharpen)
btn_reset.clicked.connect(workimage.resetImage)


app.exec()
