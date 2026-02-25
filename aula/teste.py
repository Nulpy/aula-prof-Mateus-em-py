import tkinter as tk

# lista para armazenar nome e emaill
lista_contatos = []

def adicionar():
    nome = entry_nome.get()
    email = entry_email.get()

    if not nome.replace(" ", "").isalpha():
        lb_texto.config(text="O nome não deve conter numeros")

    if nome and email:
        lista_contatos.append(f"Nome: {nome} | Email: {email} ")
        entry_nome.delete(0, tk.END)
        entry_email.delete(0, tk.END)
        lb_texto.config(text="Contato adicionado com sucesso")

def listar():
    lb_texto.config(text="\n".join(lista_contatos))

def limpar():
    entry_nome.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    lb_texto.config(text="")

root = tk.Tk()
root.title("cadastro")
root.geometry('700x400')
root.resizable(False,False)

#entries
tk.Label(root, text="Nome").pack()
entry_nome = tk.Entry(root,width= 40)
entry_nome.pack()


tk.Label(root,text= "Email:").pack()
entry_email = tk.Entry(root,width=40)
entry_email.pack()

#botoes
frame_botoes = tk.Frame(root)
frame_botoes.pack(pady=10)

btn_add = tk.Button(frame_botoes, text ="Adicionar", command=adicionar)
btn_add.grid(row = 0, column = 0, padx = 5)

btn_listar = tk.Button(frame_botoes, text="Listar", command = listar)
btn_listar.grid(row=0, column=1,padx=5)

btn_limpar = tk.Button(frame_botoes, text="Limpar", command=limpar)
btn_limpar.grid(row=0, column=2, padx=5)

#label para exib lista

lb_texto = tk.Label(root, text="", wraplength=600, justify="left")
lb_texto.pack(pady=20)




root.mainloop()