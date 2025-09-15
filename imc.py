import tkinter as tk  # importa a biblioteca Tkinter

def calculo():
    try:
        peso = float (entrada_peso.get())  # pega o que foi digitado
        altura = float (entrada_altura.get())  # pega o que foi digitado
        imc = peso/(altura **2)
   
        if imc < 18.5:
            status = ("abaixo do peso")
        elif imc < 25:
            status = ("peso ideal")
        elif imc < 30:
            status = ("sobrepeso")
        else:
            status = ("obesidade")
        rotulo_resultado.config(text=f"IMC: {imc:.2f} → {status}")
    except ValueError:
        rotulo_resultado.config(text="⚠️ Digite valores válidos para peso e altura.")


# ==============================
# Criar a janela principal
# ==============================
janela = tk.Tk()
janela.title("PESO IDEAL")  # título da janela
janela.geometry("600x600") # tamanho da janela (largura x altura)

# ==============================
# Criar um rótulo (texto)
# ==============================

#faz as colunas se expandem e ficarem centralizadas 1 expande pouco , 2 dobro , 3 triplo
janela.grid_columnconfigure(0, weight=1)
janela.grid_columnconfigure(1, weight=1)

rotulo = tk.Label(janela, text="Você está no seu peso ideal?", font=("Arial", 25))
rotulo.grid ( row=0, column=0, columnspan=2, pady=20, sticky="we") 

"""
#row=0, column=0 → o título está na primeira linha da grade e primeira coluna.
#columnspan=2 → ele ocupa duas colunas, assim não fica só alinhado à esquerda.
#sticky="we" → faz o rótulo se expandir para o West (esquerda) e East (direita),
ou seja, preenche a largura e mantém o texto centralizado.
#pady espaço acima e abaixo 

"""

# ==============================
# Criar um rótulo (entrada de dados)
# ==============================

#nome
rotulo = tk.Label(janela, text="Nome completo: ", font=("Arial", 14))
rotulo.grid (row = 1, column = 0, sticky="w", padx=20, pady=(5,0))  #alinhado a esquerda 'w' direita 'e'

entrada_nome = tk.Entry(janela, font=("Arial", 16), width=50)  
entrada_nome.grid (row = 2, column = 0, sticky="w", padx=20, pady=(5,0)) #alinhado a esquerda

#==========================================================================

#Peso
rotulo_peso = tk.Label(janela, text="Peso:", font=("Arial", 14))
rotulo_peso.grid(row=3, column=0, sticky="w", padx=20, pady=(5,0) )

entrada_peso = tk.Entry(janela, font=("Arial", 16), width=10)
entrada_peso.grid(row=4, column=0, sticky="w", padx=20, pady=(5,10))

#==========================================================================

#Altura
rotulo_altura = tk.Label(janela, text="Altura:", font=("Arial", 14))
rotulo_altura.grid(row=3, column=0, sticky="w", padx=200, pady=(5,0))

entrada_altura = tk.Entry(janela, font=("Arial", 16), width=10)
entrada_altura.grid(row=4, column=0, sticky="w", padx=200, pady=(5,10))

# ==============================
# Botão de cálculo
# ==============================
botao_calcular = tk.Button(janela, text="Calcular IMC", font=("Arial", 16), command=calculo)
botao_calcular.grid(row=5, column=0, columnspan=2, pady=20)

# ==============================
# Resultado
# ==============================
rotulo_resultado = tk.Label(janela, text="", font=("Arial", 18))
rotulo_resultado.grid(row=6, column=0, columnspan=2, pady=10, sticky="we")

# ==============================
# Executar a janela
# ==============================

janela.mainloop()
