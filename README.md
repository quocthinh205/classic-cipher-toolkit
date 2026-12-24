# 🔐 Classic Cipher Toolkit

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/Dependencies-Zero-2EA44F?style=for-the-badge" alt="Zero Dependencies">
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="MIT License">
</p>

<p align="center">
  <a href="#-tiếng-việt">🇻🇳 Tiếng Việt</a> •
  <a href="#-english">🇬🇧 English</a>
</p>

---

## 🇻🇳 Tiếng Việt

### Giới thiệu
**Classic Cipher Toolkit** là bộ công cụ mã hóa & giải mã bằng các thuật toán mật mã cổ điển viết bằng **Python thuần** (không cần cài thêm thư viện ngoài), hỗ trợ cả **giao diện menu tương tác** lẫn **dòng lệnh (CLI)** và **thư viện Python**.

### Tính năng nổi bật
| Thuật toán | Chức năng | Ghi chú |
|---|---|---|
| **Caesar Cipher** | Mã hóa, giải mã & **Brute-Force tự động** | Tự động thử toàn bộ 25 độ dịch và xếp hạng bản rõ khả thi nhất bằng phân tích tần suất ký tự (Chi-squared) + nhận diện từ phổ biến. |
| **Vigenère Cipher** | Mã hóa & giải mã | Hỗ trợ khóa chữ cái, giữ nguyên chữ hoa/thường và các ký tự đặc biệt. |
| **Atbash Cipher** | Mã hóa & giải mã | Thuật toán đối xứng đảo ngược bảng chữ cái (`A ↔ Z`, `a ↔ z`). |
| **XOR Cipher** | Mã hóa & giải mã | Hỗ trợ khóa lặp lại, mã hóa chuẩn UTF-8 (tiếng Việt đầy đủ), xuất/nhập dạng `hex` hoặc `base64`. |
| **Rail Fence Cipher** | Mã hóa & giải mã | Mã hóa hoán vị hình zíc-zắc theo số hàng (`rails >= 2`). |

### Cấu trúc dự án
```text
classic-cipher-toolkit/
├── ciphers/
│   ├── __init__.py
│   ├── caesar.py        # Mã hóa, giải mã & brute-force tự động Caesar
│   ├── vigenere.py      # Thuật toán Vigenère
│   ├── atbash.py        # Thuật toán Atbash
│   ├── xor_cipher.py    # Thuật toán XOR (Hex / Base64)
│   └── rail_fence.py    # Thuật toán Rail Fence (Zíc-zắc)
├── tests/
│   └── test_ciphers.py  # Bộ kiểm thử tự động (unittest)
├── main.py              # Điểm chạy CLI & Menu tương tác
├── LICENSE
└── README.md
```

### Cài đặt & Yêu cầu
- Yêu cầu **Python 3.8+** (không cần cài gói bên thứ ba).
```bash
git clone https://github.com/quocthinh205/classic-cipher-toolkit.git
cd classic-cipher-toolkit
```

### Hướng dẫn sử dụng

#### 1. Chế độ Menu tương tác (dễ dùng nhất)
Chạy lệnh sau không kèm tham số để mở menu chọn thuật toán:
```bash
python main.py
```

#### 2. Chế độ dòng lệnh (CLI)
- **Caesar — Mã hóa / Giải mã:**
  ```bash
  python main.py caesar encrypt -t "Hello, World!" -s 3
  # Kết quả: Khoor, Zruog!

  python main.py caesar decrypt -t "Khoor, Zruog!" -s 3
  # Kết quả: Hello, World!
  ```
- **Caesar — Brute-Force tự động (không cần biết khóa `shift`):**
  ```bash
  python main.py caesar bruteforce -t "Rkkrtb rk urne! Kyv jvtivk dvjjrxv zj ivrup."
  # Hiển thị Top 5 kết quả khả thi nhất (thêm --top 25 để xem toàn bộ 25 trường hợp)
  ```
- **Vigenère:**
  ```bash
  python main.py vigenere encrypt -t "Attack at Dawn!" -k "LEMON"
  python main.py vigenere decrypt -t "Lxfopv ef Rnhr!" -k "LEMON"
  ```
- **Atbash:**
  ```bash
  python main.py atbash -t "Hello World"
  # Kết quả: Svool Dliow
  ```
- **XOR (hỗ trợ `hex` hoặc `base64`):**
  ```bash
  python main.py xor encrypt -t "Xin chào Việt Nam" -k "secret" -f hex
  python main.py xor decrypt -t "<chuoi_hex>" -k "secret" -f hex
  ```
- **Rail Fence:**
  ```bash
  python main.py railfence encrypt -t "WEAREDISCOVEREDFLEEATONCE" -r 3
  python main.py railfence decrypt -t "WECRLTEERDSOEEFEAOCAIVDEN" -r 3
  ```
- **Đọc / Ghi trực tiếp từ file:** Dùng `-i <file_vao>` và `-o <file_ra>`:
  ```bash
  python main.py caesar encrypt -i input.txt -o encrypted.txt -s 5
  ```

#### 3. Dùng như thư viện Python
```python
from ciphers import caesar, vigenere, atbash, xor_cipher, rail_fence

cipher_text = caesar.encrypt("Attack at dawn!", 17)
best_match = caesar.auto_crack(cipher_text)
print(best_match)
# {'shift': 17, 'plaintext': 'Attack at dawn!', 'score': ...}
```

#### 4. Chạy bộ kiểm thử (Unit Tests)
```bash
python -m unittest discover -s tests -v
```

---

## 🇬🇧 English

### Introduction
**Classic Cipher Toolkit** is a zero-dependency **Python** toolkit for encrypting, decrypting, and analyzing classical ciphers. It works as an **interactive terminal app**, a **command-line interface (CLI)**, and an importable **Python library**.

### Features
| Algorithm | Capabilities | Highlights |
|---|---|---|
| **Caesar Cipher** | Encrypt, Decrypt & **Auto Brute-Force** | Automatically tests all 25 shifts and ranks the most likely plaintext using Chi-squared English frequency analysis + common-word scoring. |
| **Vigenère Cipher** | Encrypt & Decrypt | Alphabetic key support, preserving original letter casing and punctuation. |
| **Atbash Cipher** | Encrypt & Decrypt | Symmetric alphabet mirror (`A ↔ Z`, `a ↔ z`). |
| **XOR Cipher** | Encrypt & Decrypt | Repeating-key bytewise XOR with full UTF-8 support and safe `hex` / `base64` output encoding. |
| **Rail Fence Cipher** | Encrypt & Decrypt | Zig-zag transposition cipher for any number of rails (`rails >= 2`). |

### Project Structure
```text
classic-cipher-toolkit/
├── ciphers/
│   ├── __init__.py
│   ├── caesar.py        # Caesar cipher & automatic brute-force cracker
│   ├── vigenere.py      # Vigenère cipher
│   ├── atbash.py        # Atbash cipher
│   ├── xor_cipher.py    # Repeating-key XOR cipher (Hex / Base64)
│   └── rail_fence.py    # Rail Fence (Zig-Zag) cipher
├── tests/
│   └── test_ciphers.py  # Unit test suite
├── main.py              # CLI & interactive menu entry point
├── LICENSE
└── README.md
```

### Requirements & Setup
- Requires **Python 3.8+** (no external packages needed).
```bash
git clone https://github.com/quocthinh205/classic-cipher-toolkit.git
cd classic-cipher-toolkit
```

### Usage

#### 1. Interactive Menu Mode
Run without arguments to open the interactive prompt:
```bash
python main.py
```

#### 2. Command-Line Interface (CLI)
- **Caesar — Encrypt / Decrypt:**
  ```bash
  python main.py caesar encrypt -t "Hello, World!" -s 3
  # Output: Khoor, Zruog!

  python main.py caesar decrypt -t "Khoor, Zruog!" -s 3
  # Output: Hello, World!
  ```
- **Caesar — Automatic Brute-Force (no shift key needed):**
  ```bash
  python main.py caesar bruteforce -t "Rkkrtb rk urne! Kyv jvtivk dvjjrxv zj ivrup."
  # Displays the Top 5 ranked candidates (pass --top 25 to show all 25 shifts)
  ```
- **Vigenère:**
  ```bash
  python main.py vigenere encrypt -t "Attack at Dawn!" -k "LEMON"
  python main.py vigenere decrypt -t "Lxfopv ef Rnhr!" -k "LEMON"
  ```
- **Atbash:**
  ```bash
  python main.py atbash -t "Hello World"
  # Output: Svool Dliow
  ```
- **XOR (`hex` or `base64` format):**
  ```bash
  python main.py xor encrypt -t "Hello Secret" -k "mykey" -f hex
  python main.py xor decrypt -t "<hex_string>" -k "mykey" -f hex
  ```
- **Rail Fence:**
  ```bash
  python main.py railfence encrypt -t "WEAREDISCOVEREDFLEEATONCE" -r 3
  python main.py railfence decrypt -t "WECRLTEERDSOEEFEAOCAIVDEN" -r 3
  ```
- **File Input / Output:** Use `-i <input_file>` and `-o <output_file>`:
  ```bash
  python main.py caesar encrypt -i input.txt -o encrypted.txt -s 5
  ```

#### 3. Python Library API
```python
from ciphers import caesar, vigenere, atbash, xor_cipher, rail_fence

encrypted = vigenere.encrypt("Attack at Dawn!", "LEMON")
decrypted = vigenere.decrypt(encrypted, "LEMON")

# Auto-crack Caesar ciphertext
best = caesar.auto_crack(caesar.encrypt("The secret message is ready.", 11))
print(best["shift"], best["plaintext"])
```

#### 4. Running Tests
```bash
python -m unittest discover -s tests -v
```

---

## 📄 License
Distributed under the **MIT License**. See [LICENSE](LICENSE) for details.
