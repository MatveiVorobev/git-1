def caesar_shift(text, shift):
    result = []
    for c in text:
        if 'A' <= c <= 'Z':
            result.append(chr((ord(c) - 65 + shift) % 26 + 65))
        elif 'a' <= c <= 'z':
            result.append(chr((ord(c) - 97 + shift) % 26 + 97))
        else:
            result.append(c)
    return ''.join(result)


def encrypt(shift, input_file, output_file="encrypted.txt"):
    with open(input_file, 'r') as f:
        text = f.read()
    encrypted = caesar_shift(text, shift)
    with open(output_file, 'w') as f:
        f.write(encrypted)


def decrypt(shift, input_file, output_file="decrypted.txt"):
    with open(input_file, 'r') as f:
        text = f.read()
    decrypted = caesar_shift(text, -shift)
    with open(output_file, 'w') as f:
        f.write(decrypted)


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 4:
        print("Ошибка: недостаточно аргументов.")
        print("Использование:")
        print("  python3 caesar.py encrypt <сдвиг> <входной файл> [выходной файл]")
        print("  python3 caesar.py decrypt <сдвиг> <входной файл> [выходной файл]")
        sys.exit(1)
    
    mode = sys.argv[1]
    shift = int(sys.argv[2])
    input_file = sys.argv[3]
    output_file = sys.argv[4] if len(sys.argv) > 4 else None
    
    if mode == "encrypt":
        encrypt(shift, input_file, output_file or "encrypted.txt")
    elif mode == "decrypt":
        decrypt(shift, input_file, output_file or "decrypted.txt")
    else:
        print("Ошибка: неизвестный режим. Используйте 'encrypt' или 'decrypt'.")
        sys.exit(1)
