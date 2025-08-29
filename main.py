import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QFileDialog, QMessageBox, QHBoxLayout, QWidget
from PyQt6.QtGui import QPixmap, QImage
from PyQt6.QtCore import Qt
from PIL import Image

class ImageBrowser(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PNG Image Browser")
        self.setGeometry(100, 100, 800, 600)

        # Create menu bar
        menubar = self.menuBar()
        filemenu = menubar.addMenu("File")
        open_action = filemenu.addAction("Open PNG")
        open_action.triggered.connect(self.open_image)
        exit_action = filemenu.addAction("Exit")
        exit_action.triggered.connect(self.close)

        # Central widget with layout for images
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QHBoxLayout(central_widget)

        self.rgb_label = QLabel("RGB Image")
        self.rgb_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.rgb_label)

        self.alpha_label = QLabel("Alpha Channel (Grayscale)")
        self.alpha_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.alpha_label)

    def open_image(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Select PNG Image", "", "PNG files (*.png)")
        if not file_path:
            return

        try:
            image = Image.open(file_path)
            if image.mode != 'RGBA':
                QMessageBox.critical(self, "Error", "Selected image must be a PNG with alpha channel (RGBA mode).")
                return

            # Extract RGB without alpha
            rgb_img = image.convert('RGB')

            # Extract alpha channel as grayscale
            alpha_img = image.getchannel('A')

            # Convert RGB to QImage (Format_RGB888)
            rgb_data = rgb_img.tobytes()
            q_rgb = QImage(rgb_data, rgb_img.width, rgb_img.height, rgb_img.width * 3, QImage.Format.Format_RGB888)
            pix_rgb = QPixmap.fromImage(q_rgb)
            self.rgb_label.setPixmap(pix_rgb.scaled(400, 400, Qt.AspectRatioMode.KeepAspectRatio))

            # Convert alpha to QImage (Format_Grayscale8)
            alpha_data = alpha_img.tobytes()
            q_alpha = QImage(alpha_data, alpha_img.width, alpha_img.height, alpha_img.width, QImage.Format.Format_Grayscale8)
            pix_alpha = QPixmap.fromImage(q_alpha)
            self.alpha_label.setPixmap(pix_alpha.scaled(400, 400, Qt.AspectRatioMode.KeepAspectRatio))

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to open image: {str(e)}")

def main():
    app = QApplication(sys.argv)
    window = ImageBrowser()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()