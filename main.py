import tkinter as tk


texto = input("Digita algo: ")
#configurações da janela
janela = tk.Tk()
janela.title("Teste")
janela.geometry("300x100+20+20")

#criar e posicionar label
lblMsg = tk.Label(janela, text=texto)
lblMsg.pack()

#Exibir janela
janela.mainloop()
