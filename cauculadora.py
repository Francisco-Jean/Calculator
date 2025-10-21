import tkinter as tk

# Função para atualizar o visor
def click(event):
    text = event.widget.cget("text")
    if text == "=":
        try:
            result = eval(str(screen.get()))
            screen.set(result)
        except Exception as e:
            screen.set("Erro")
    elif text == "C":
        screen.set("")
    else:
        screen.set(screen.get() + text)

# Criando a janela principal
root = tk.Tk()
root.title("Calculadora Python")
root.geometry("300x400")
root.resizable(False, False)

# Criando o visor
screen = tk.StringVar()
entry = tk.Entry(root, textvar=screen, font="Arial 20 bold", bd=10, relief=tk.SUNKEN, justify="right")
entry.pack(fill="both", ipadx=8, pady=10, padx=10)

# Botões da calculadora
buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', 'C', '+'],
    ['=']
]

# Criando os botões na janela
for row in buttons:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill="both")
    for text in row:
        button = tk.Button(frame, text=text, font="Arial 18 bold", relief=tk.RAISED, border=1)
        button.pack(side="left", expand=True, fill="both")
        button.bind("<Button-1>", click)

root.mainloop()
