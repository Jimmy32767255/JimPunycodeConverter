import tkinter as tk
from tkinter import messagebox
import idna
from loguru import logger

def punycode_encode():
    domain = entry_input.get()
    if not domain:
        messagebox.showwarning("警告", "请输入域名！")
        logger.warning("用户尝试编码空域名。")
        return
    try:
        encoded_domain = idna.encode(domain).decode('ascii')
        entry_output.delete(0, tk.END)
        entry_output.insert(0, encoded_domain)
        logger.info(f"域名 '{domain}' 编码为 '{encoded_domain}'。")
    except Exception as e:
        messagebox.showerror("错误", f"编码失败: {e}")
        logger.error(f"编码域名 '{domain}' 失败: {e}")

def punycode_decode():
    punycode_domain = entry_input.get()
    if not punycode_domain:
        messagebox.showwarning("警告", "请输入Punycode域名！")
        logger.warning("用户尝试解码空Punycode域名。")
        return
    try:
        decoded_domain = idna.decode(punycode_domain)
        entry_output.delete(0, tk.END)
        entry_output.insert(0, decoded_domain)
        logger.info(f"Punycode域名 '{punycode_domain}' 解码为 '{decoded_domain}'。")
    except Exception as e:
        messagebox.showerror("错误", f"解码失败: {e}")
        logger.error(f"解码Punycode域名 '{punycode_domain}' 失败: {e}")

# GUI设置
root = tk.Tk()
root.title("Punycode 转换器")

label_input = tk.Label(root, text="输入域名/Punycode:")
label_input.grid(row=0, column=0, padx=10, pady=10)

entry_input = tk.Entry(root, width=50)
entry_input.grid(row=0, column=1, padx=10, pady=10)

button_encode = tk.Button(root, text="编码 (域名 -> Punycode)", command=punycode_encode)
button_encode.grid(row=1, column=0, padx=10, pady=5)

button_decode = tk.Button(root, text="解码 (Punycode -> 域名)", command=punycode_decode)
button_decode.grid(row=1, column=1, padx=10, pady=5)

label_output = tk.Label(root, text="输出结果:")
label_output.grid(row=2, column=0, padx=10, pady=10)

entry_output = tk.Entry(root, width=50)
entry_output.grid(row=2, column=1, padx=10, pady=10)

root.mainloop()