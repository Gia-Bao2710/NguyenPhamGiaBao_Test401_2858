import math

class TranspositionCipher:
    def encrypt(self, text, key):
        # Chia văn bản thành các cột
        ciphertext = [''] * key
        for col in range(key):
            pointer = col
            while pointer < len(text):
                ciphertext[col] += text[pointer]
                pointer += key
        return ''.join(ciphertext)

    def decrypt(self, ciphertext, key):
        # Tính toán chính xác số hàng, số cột và các ô trống (shaded boxes)
        num_cols = math.ceil(len(ciphertext) / key)
        num_rows = key
        num_shaded_boxes = (num_cols * num_rows) - len(ciphertext)

        plaintext = [''] * num_cols
        column = 0
        row = 0

        # Lắp ghép lại chuỗi giải mã
        for symbol in ciphertext:
            plaintext[column] += symbol
            column += 1
            
            # Nếu chạm đáy cột, hoặc chạm ô trống bị dư ra, thì nhảy sang cột mới
            if (column == num_cols) or (column == num_cols - 1 and row >= num_rows - num_shaded_boxes):
                column = 0
                row += 1

        return ''.join(plaintext)