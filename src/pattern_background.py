from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QImage, QPainter, QPen, QColor


class PatternBackground(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.spacing = 96
        self.arm = 1

    def paintEvent(self, event):
        ratio = self.devicePixelRatioF()
        pixel_width = round(self.width() * ratio)
        pixel_height = round(self.height() * ratio)

        image = QImage(
            pixel_width,
            pixel_height,
            QImage.Format.Format_ARGB32_Premultiplied,
        )
        image.fill(QColor("#1b1b1b"))

        painter = QPainter(image)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, False)
        pen = QPen(QColor("#3C3C3C"))
        pen.setWidth(1)
        painter.setPen(pen)
        spacing_px = max(1, round(self.spacing * ratio))
        arm_px = max(1, round(self.arm * ratio))
        y = (pixel_height // 2) % spacing_px

        while y < pixel_height:
            x = (spacing_px // 2) % spacing_px

            while x < pixel_width:
                painter.drawLine(x - arm_px, y - arm_px, x + arm_px, y + arm_px)
                painter.drawLine(x - arm_px, y + arm_px, x + arm_px, y - arm_px)
                x += spacing_px

            y += spacing_px

        painter.end()

        image.setDevicePixelRatio(ratio)
        screen = QPainter(self)
        screen.fillRect(self.rect(), QColor("#1b1b1b"))
        screen.drawImage(0, 0, image)