import tkinter as tk
import main as main
from tkinter.filedialog import askopenfilename, askdirectory

#Настройки окна
root = tk.Tk()
root.geometry('1920x1080')
file_path_encrypt = ''
file_path_decrypt = ''
file_save_path_en = ''

#поля
lbl = tk.Label(root, text = "Текст для шифрования: ")
lbl.grid()

lbl_out = tk.Label(root, text = "Данные из изображения:")
lbl_out.grid()

txt = tk.Entry(root, width=10)
txt.grid(column =1, row =0)

#функции кнопок
def Open_file_en():
    global file_path_encrypt
    file_path_encrypt = askopenfilename()

def Open_file_de():
    global file_path_decrypt
    file_path_decrypt = askopenfilename()

def Stega_en():
    global  file_save_path_en
    file_save_path_en = askdirectory()
    main.stega_encrypt(file_path_encrypt, txt.get(), file_save_path_en)

def Stega_decript():
    res = main.stega_decrypt(file_path_decrypt)
    lbl_out.configure(text = "Зашифрованный текст" + "    " + res)


btn_stega_en = tk.Button(root, text= 'Зашифровать', fg= 'Green', command=Stega_en)
btn_open_file_en = tk.Button(root, text = 'Выбрать файл для шифрования', fg= 'black', command=Open_file_en)
btn_open_file_de = tk.Button(root, text = 'Выбрать файл', fg= 'black', command=Open_file_de)
btn_stega_de = tk.Button(root, text= 'Расшифровать', fg= 'Red', command=Stega_decript)

#расположение кнопок
btn_open_file_en.grid(column = 2, row = 0)
btn_stega_en.grid(column = 2, row = 1)
btn_open_file_de.grid(column = 5, row= 0)
btn_stega_de.grid(column = 5, row= 1)

root.mainloop()
