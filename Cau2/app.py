import sys
from PyQt5.QtWidgets import QApplication, QDialog
from PyQt5 import uic

# Nhập thuật toán đã có trong thư mục transposition
from transposition.transposition_cipher import TranspositionCipher

class TranspositionApp(QDialog):
    def __init__(self):
        super().__init__()
        
        # Tải file giao diện UI (đảm bảo transposition.ui nằm cùng thư mục với app.py)
        uic.loadUi('transposition.ui', self)

        # Khởi tạo thuật toán Transposition
        self.cipher = TranspositionCipher()

        # Kết nối sự kiện click của các nút bấm với hàm xử lý
        self.btnEncrypt.clicked.connect(self.encrypt_text)
        self.btnDecrypt.clicked.connect(self.decrypt_text)

    def encrypt_text(self):
        # Lấy dữ liệu từ giao diện (sử dụng .text() do công cụ của bạn là QLineEdit)
        text = self.txtInput.text()
        key_str = self.txtKey.text()
        
        # Xử lý và in kết quả
        if text and key_str:
            try:
                # Ép kiểu khóa sang số nguyên (int) vì thuật toán Transposition yêu cầu chia cột bằng số
                key_int = int(key_str) 
                
                # Gọi hàm mã hóa
                result = self.cipher.encrypt(text, key_int)
                
                # Hiển thị kết quả ra màn hình
                self.txtOutput.setText(result) 
            except ValueError:
                # Xử lý ngoại lệ nếu người dùng vô tình nhập chữ thay vì số vào ô Khóa
                self.txtOutput.setText("Lỗi: Khóa (Key) phải là một con số (Ví dụ: 3)!")
        else:
            self.txtOutput.setText("Vui lòng nhập đầy đủ văn bản và khóa!")

    def decrypt_text(self):
        # Lấy dữ liệu từ ô CIPHERTEXT (ô bên dưới) thay vì ô bên trên
        ciphertext = self.txtOutput.text()
        key_str = self.txtKey.text()
        
        # Xử lý và in kết quả
        if ciphertext and key_str:
            try:
                # Ép kiểu khóa sang số nguyên
                key_int = int(key_str) 
                
                # Gọi hàm giải mã
                result = self.cipher.decrypt(ciphertext, key_int)
                
                # Hiển thị kết quả NGƯỢC LÊN màn hình ở ô PLAINTEXT (ô bên trên)
                self.txtInput.setText(result)
            except ValueError:
                self.txtInput.setText("Lỗi: Khóa (Key) phải là một con số (Ví dụ: 3)!")
        else:
            self.txtInput.setText("Vui lòng có đủ Ciphertext ở ô dưới và Khóa!")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = TranspositionApp()
    window.show() # Hiển thị giao diện
    sys.exit(app.exec_())