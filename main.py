import tkinter as tk

#configurações da janela
janela = tk.Tk()
janela.title("Teste")
janela.geometry("300x100+20+20")

#criar e posicionar label
lblMsg = tk.Label(janela, text="Teste")
lblMsg.pack()

#Exibir janela
janela.mainloop()
