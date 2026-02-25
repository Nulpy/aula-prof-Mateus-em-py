import tkinter as tk

def event_bt_anterior():
    '''Evento chamado quando o botão proximo for pressionado'''
    global indice_atual
    if indice_atual > 0:
        indice_atual -= 1
        lb_texto.config(text=lista_instrucoes)


def event_bt_proximo():
    '''Evento chamado quando o botão proximo for pressionado'''
    global indice_atual
    if indice_atual < len(lista_instrucoes):
        indice_atual += 1
        lb_texto.config(text=lista_instrucoes[indice_atual])


root = tk.Tk()
root.resizable(width=False, height=False)
root.geometry('700x300')
root.title('Aula teste navegador de algoritmos')

lista_instrucoes = [
    'Receita bolo simples.',
    '1. Bata as claras em neve e reserve.',
    '2. Misture as gemas, a margarina e o açúcar até obter uma massa homogênea.',
    '3. Acrescente o leite e a farinha de trigo aos poucos, sem parar de bater.',
    '4. Por último, adicione as claras em neve e o fermento.',
    '5. Despeje a massa em uma forma grande de furo central untada e enfarinhada.',
    '6. Asse em forno médio 180 °C, preaquecido, por aproximadamente 40 minutos ou ao furar o bolo com um garfo, este saia limpo.'
    ]

indice_atual = 0


lb_texto = tk.Label(root, text= lista_instrucoes[indice_atual], wraplength=400, font= ('Arial', 24))
lb_texto.pack(ipady=10)

frame_botoes = tk.Frame(root)   
frame_botoes.pack(pady=10)

bt_anterior = tk.Button(frame_botoes,text='Anterior', command= event_bt_anterior, font=('Arial', 25))
bt_anterior.pack(side='left', padx=10)

bt_proximo = tk.Button(frame_botoes, text='Proximo', command= event_bt_proximo, font=('Arial', 25))
bt_proximo.pack(side='left', padx=10)
root.mainloop()