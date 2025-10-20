import tkinter as tk

def calculate():
    try:
        result = eval(entry.get())
        label_result.config(text=f"Result: {result}")
    except Exception:
        label_result.config(text="Error")

root = tk.Tk()
root.title("Simple Calculator")

entry = tk.Entry(root, width=30)
entry.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

btn_calc = tk.Button(root, text="Calculate", command=calculate)
btn_calc.grid(row=1, column=0, padx=10, pady=5)

btn_clear = tk.Button(root, text="Clear", command=lambda: entry.delete(0, tk.END))
btn_clear.grid(row=1, column=1, padx=10, pady=5)

label_result = tk.Label(root, text="Result: ")
label_result.grid(row=2, column=0, columnspan=2, padx=10, pady=10)

root.mainloop()