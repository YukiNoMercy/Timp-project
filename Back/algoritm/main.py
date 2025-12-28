import os.path
from PIL import Image, ImageDraw
from random import randint
from re import findall
import numpy as np

def stega_encrypt(path, text, save_path):
    img = Image.open(path)
    draw = ImageDraw.Draw(img)
    width, height = img.size
    binary_text = ''.join(format(ord(char), '08b') for char in text)
    binary_text += '0' * 32
    img_array = np.array(img)
    max_bits = width * height * 3

    if len(binary_text) > max_bits:
        raise ValueError(f"Текст слишком длинный. Максимум символов: {max_bits // 8}")

    bit_index = 0
    for y in range(height):
        for x in range(width):
            if bit_index >= len(binary_text):
                break
            pixel = img_array[y, x]
            for channel in range(3):
                if bit_index >= len(binary_text):
                    break
                img_array[y, x, channel] = (pixel[channel] & 0b11111110) | int(binary_text[bit_index])
                bit_index += 1

    encoded_img = Image.fromarray(img_array.astype('uint8'))
    if not os.path.exists(save_path) : os.makedirs(save_path)

    encoded_img.save(os.path.join(save_path, "newimage.png"))
    print(f"Сообщение скрыто в {save_path}")
    print(f"Скрыто символов: {len(text)}")

def stega_decrypt(path_im):
    img = Image.open(path_im)
    img = img.convert('RGB')
    img_array = np.array(img)
    width, height = img.size

    extracted_bits = []
    for y in range(height):
        for x in range(width):
            pixel = img_array[y, x]
            for channel in range(3):
                # Извлекаем младший бит
                extracted_bits.append(str(pixel[channel] & 1))

    bytes_list = []
    for i in range(0, len(extracted_bits), 8):
        byte_bits = extracted_bits[i:i + 8]
        if len(byte_bits) < 8:
            break
        byte_str = ''.join(byte_bits)
        bytes_list.append(byte_str)

        if len(bytes_list) >= 4 and all(b == '00000000' for b in bytes_list[-4:]):
            break

    text = ''
    for byte_str in bytes_list:
        # Если встретили байт 0 (конец строки в C-стиле)
        if byte_str == '00000000':
            break
        text += chr(int(byte_str, 2))

    return text