from tkinter import *
from tkinter import ttk, messagebox
import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from datetime import datetime

# importando as funções de cálculos
from main_code import * 

# cores
cor_0 = "#595959"
cor_fundo_1 = "#ECE9E2"
cor_fundo_2 = "#595959"
cor_letra = "#403d3d"

# criando a janela 
janela = Tk()
janela.title("Folha de Pagamento")
janela.geometry('490x610')
janela.configure(background=cor_fundo_1)
janela.resizable(width=FALSE, height=FALSE)

# Frames
frameCima = Frame(janela, width=500, height=70, bg=cor_fundo_1, relief="flat")
frameCima.grid(row=0, column=0, columnspan=3, sticky=NSEW)

frameMeio = Frame(janela, width=500, height=300, bg=cor_fundo_1, relief="solid")
frameMeio.grid(row=1, column=0, columnspan=3, sticky=NSEW)
frameMeio_H = Frame(frameMeio, width=500, height=50, bg=cor_fundo_1, relief="solid")
frameMeio_H.grid(row=0, column=0, sticky=NSEW)
frameMeio_B = Frame(frameMeio, width=500, height=200, bg=cor_fundo_1, relief="solid")
frameMeio_B.grid(row=1, column=0, sticky=NSEW)

frameBaixo = Frame(janela, width=500, height=150, bg=cor_fundo_1, relief="raised")
frameBaixo.grid(row=2, column=0, columnspan=3, pady=10, sticky=NSEW)
frameBaixo_P = Frame(frameBaixo, width=500, height=100, bg=cor_fundo_1, relief="raised")
frameBaixo_P.grid(row=0, column=0, sticky=NSEW)
frameBaixo_D = Frame(frameBaixo, width=500, height=100, bg=cor_fundo_1, relief="raised")
frameBaixo_D.grid(row=1, column=0, sticky=NSEW)

frameBaixo_S = Frame(frameBaixo, width=500, height=100, bg=cor_fundo_1, relief="raised")
frameBaixo_S.grid(row=2, column=0, sticky=NSEW)

frameMenu = Frame(janela, width=500, height=50, bg=cor_fundo_1, relief="raised")
frameMenu.grid(row=3, column=0, columnspan=3, sticky=NSEW)

# Frame Cima --------------------------------------------------------------------------
app_logo = Label(frameCima, text="Folha de Pagamento", compound=LEFT, padx=5, anchor=NW,
                 font=('Arial', 22), bg=cor_fundo_1, fg=cor_fundo_2)
app_logo.place(x=10, y=20)

# Funções -----------------------------------------------------------------------------

# função para formatar moeda (R$) 
def format_currency(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

# função para validar CPF
def validar_cpf(cpf):
    cpf = ''.join(filter(str.isdigit, cpf))
    if len(cpf) != 11 or cpf == cpf[0] * 11:
        return False
    soma = sum(int(cpf[i]) * (10 - i) for i in range(9))
    resto = (soma * 10) % 11
    if resto == 10: resto = 0
    if resto != int(cpf[9]):
        return False
    soma = sum(int(cpf[i]) * (11 - i) for i in range(10))
    resto = (soma * 10) % 11
    if resto == 10: resto = 0
    if resto != int(cpf[10]):
        return False
    return True

# função para limpar os campos
def limpar_campos():
    e_nome.delete(0, 'end')
    e_cpf.delete(0, 'end')
    e_cargo.delete(0, 'end')
    e_salario.delete(0, 'end')
    e_horas.delete(0, 'end')
    app_salario['text'] = ''
    app_horas['text'] = ''
    app_inss['text'] = ''
    app_irrf['text'] = ''
    app_salario_receber['text'] = format_currency(0)

# gerar pdf
def gerar_pdf():
    if e_salario.get() == '' or e_horas.get() == '' or e_nome.get() == '' or e_cpf.get() == '' or e_cargo.get() == '':
        messagebox.showerror('Erro', 'Preencha todos os campos')
        return
    
    if not validar_cpf(e_cpf.get()):
        messagebox.showerror('Erro', 'Informe um CPF válido.')
        return
    
    try:
        salario_bruto = float(e_salario.get())
        horas_extras = float(e_horas.get())
        nome = e_nome.get()
        cpf = e_cpf.get()
        cargo = e_cargo.get()
    except ValueError:
        messagebox.showerror('Erro de Formato', 'Os campos "Salário Bruto" e "Horas Extras" devem ser números.')
        return

    c = canvas.Canvas(f"holerite_{nome.split()[0]}.pdf", pagesize=letter)
    
    # --- =cabeçalho ---
    c.setFillColorRGB(0.2, 0.4, 0.8)
    c.rect(0, 720, 612, 100, fill=1)
    
    if os.path.exists('logotipo-empresa.png'):
        c.drawImage('logotipo-empresa.png', 50, 725, width=150, height=60)

    nome_empresa = 'ernduss'
    endereco_empresa = 'Brasil, São Paulo'
    c.setFont("Helvetica-Bold", 16)
    c.setFillColorRGB(1,1,1)
    c.drawString(220, 760, nome_empresa)
    c.setFont("Helvetica", 12)
    c.drawString(220, 740, endereco_empresa)
    
    # --- mês ano/referência ---
    mes_ano = datetime.now().strftime("%B/%Y")
    c.setFont("Helvetica", 12)
    c.setFillColorRGB(1,1,1)
    c.drawString(450, 740, f"Ref: {mes_ano}")

    # --- Dados do Trabalhador ---
    c.setStrokeColorRGB(0,0,0)
    c.setLineWidth(1)
    c.line(50, 720, 562, 720)

    dados_pessoais = {"Nome": nome, "CPF": cpf, "Cargo": cargo}
    c.setFillColorRGB(0,0,0)
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, 690, "Dados Pessoais do Trabalhador")
    c.setFont("Helvetica", 12)
    vertical_pos = 670
    for chave, valor in dados_pessoais.items():
        c.drawString(70, vertical_pos, f"{chave}: {valor}")
        vertical_pos -= 20

    # --- linha divisória ---
    c.line(50, vertical_pos + 5, 562, vertical_pos + 5)

    # --- cálculos ---
    provento_horas_extras = calcular_hora_extra(salario_bruto, horas_extras)
    desconto_inss = calcular_inss(salario_bruto)
    desconto_irrf = calcular_irrf(salario_bruto - desconto_inss)
    total_proventos = salario_bruto + provento_horas_extras
    total_descontos = desconto_inss + desconto_irrf
    liquido_receber = total_proventos - total_descontos

    # --- seção de proventos e descontos  ---
    y_start_section = vertical_pos - 20
    
    # coluna da esquerda: proventos
    c.setFont("Helvetica-Bold", 14)
    c.drawString(70, y_start_section, "Proventos")
    c.setFont("Helvetica", 12)
    c.drawString(70, y_start_section - 20, f"Salário Bruto: {format_currency(salario_bruto)}")
    c.drawString(70, y_start_section - 40, f"Horas Extras: {format_currency(provento_horas_extras)}")
    c.setFont("Helvetica-Bold", 12)
    c.drawString(70, y_start_section - 60, f"Total Proventos: {format_currency(total_proventos)}")

    # coluna da direita: descontos
    c.setFont("Helvetica-Bold", 14)
    c.drawString(350, y_start_section, "Descontos")
    c.setFont("Helvetica", 12)
    c.drawString(350, y_start_section - 20, f"INSS: {format_currency(desconto_inss)}")
    c.drawString(350, y_start_section - 40, f"IRRF: {format_currency(desconto_irrf)}")
    c.setFont("Helvetica-Bold", 12)
    c.drawString(350, y_start_section - 60, f"Total Descontos: {format_currency(total_descontos)}")

    # --- linha divisória ---
    y_final_section = y_start_section - 80
    c.line(50, y_final_section, 562, y_final_section)

    # --- valor líquido ---
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y_final_section - 30, f"Líquido a receber: {format_currency(liquido_receber)}")

    # --- assinatura ---
    assinatura_linha = "_____________________________"
    responsavel_texto = "Assinatura do Responsável"
    c.setFont("Helvetica-Bold", 12)
    c.drawRightString(562, y_final_section - 100, assinatura_linha)
    c.setFont("Helvetica", 10)
    c.drawRightString(562, y_final_section - 115, responsavel_texto)

    c.save()
    messagebox.showinfo("Sucesso", f"Arquivo holerite_{nome.split()[0]}.pdf foi gerado com sucesso!")

def calcular():
    if e_salario.get() == '' or e_horas.get() == '':
        messagebox.showerror('Erro', 'Preencha os campos de salário e horas extras.')
        return
    
    if not validar_cpf(e_cpf.get()):
        messagebox.showerror('Erro', 'Informe um CPF válido para calcular.')
        return
    
    try:
        salario_bruto = float(e_salario.get())
        horas_extras = float(e_horas.get())
    except ValueError:
        messagebox.showerror('Erro de Formato', 'Os campos "Salário Bruto" e "Horas Extras" devem ser números.')
        return

    desconto_inss = calcular_inss(salario_bruto)
    salario_liquido = salario_bruto - desconto_inss
    desconto_irrf = calcular_irrf(salario_liquido)
    provento_horas_extras = calcular_hora_extra(salario_bruto, horas_extras)
    salario_final = salario_liquido + provento_horas_extras - desconto_irrf

    app_salario['text'] = format_currency(salario_bruto)
    app_horas['text'] = format_currency(provento_horas_extras)
    app_inss['text'] = format_currency(desconto_inss)
    app_irrf['text'] = format_currency(desconto_irrf)
    app_salario_receber['text'] = format_currency(salario_final)

# Frame Meio - cabeçalho --------------------------------------------------------------
app_label = Label(frameMeio_H, text="Dados do Trabalhador", compound=LEFT, padx=5, anchor=NW,
                  font=('Arial', 13), bg=cor_fundo_1, fg=cor_0)
app_label.place(x=10, y=7)

app_linha = Label(frameMeio_H, width=270, anchor=NW, font=('Verdana', 1), bg=cor_0)
app_linha.place(x=190, y=17)
app_linha2 = Label(frameMeio_H, width=270, anchor=NW, font=('Verdana', 1), bg=cor_fundo_1)
app_linha2.place(x=190, y=19)

l_nome = Label(frameMeio_B, text="Nome*", anchor=NW,
                  font=('Ivy', 10), bg=cor_fundo_1, fg=cor_letra)
l_nome.grid(row=0, column=0, padx=20, pady=5, sticky=NSEW)
e_nome = Entry(frameMeio_B, width=25, justify='left', relief=SOLID)
e_nome.grid(row=0, column=1, pady=5, sticky=NSEW)

l_cpf = Label(frameMeio_B, text="CPF*", anchor=NW,
                  font=('Ivy', 10), bg=cor_fundo_1, fg=cor_letra)
l_cpf.grid(row=1, column=0, padx=20, pady=5, sticky=NSEW)
e_cpf = Entry(frameMeio_B, width=25, justify='left', relief=SOLID)
e_cpf.grid(row=1, column=1, pady=5, sticky=NSEW)

l_cargo = Label(frameMeio_B, text="Cargo*", anchor=NW,
                  font=('Ivy', 10), bg=cor_fundo_1, fg=cor_letra)
l_cargo.grid(row=2, column=0, padx=20, pady=5, sticky=NSEW)
e_cargo = Entry(frameMeio_B, width=25, justify='left', relief=SOLID)
e_cargo.grid(row=2, column=1, pady=5, sticky=NSEW)

l_salario = Label(frameMeio_B, text="Salário Bruto", anchor=NW,
                  font=('Ivy', 10), bg=cor_fundo_1, fg=cor_letra)
l_salario.grid(row=3, column=0, padx=20, pady=5, sticky=NSEW)
e_salario = Entry(frameMeio_B, width=25, justify='center', relief=SOLID)
e_salario.grid(row=3, column=1, pady=5, sticky=NSEW)

l_horas = Label(frameMeio_B, text="Horas Extras*", anchor=NW,
                  font=('Ivy', 10), bg=cor_fundo_1, fg=cor_letra)
l_horas.grid(row=3, column=2, padx=20, pady=5, sticky=NSEW)
e_horas = Entry(frameMeio_B, width=8, justify='center', relief=SOLID)
e_horas.grid(row=3, column=3, pady=5, sticky=NSEW)

# Frame baixo ----------------------------------------------------------------
app_label = Label(frameBaixo_P, text="Proventos", compound=LEFT, padx=5, anchor=NW,
                  font=('Arial', 13), bg=cor_fundo_1, fg=cor_0)
app_label.place(x=10, y=7)

app_linha = Label(frameBaixo_P, width=360, anchor=NW, font=('Verdana', 1), bg=cor_0)
app_linha.place(x=100, y=18)
app_linha = Label(frameBaixo_P, width=360, anchor=NW, font=('Verdana', 1), bg=cor_fundo_1)
app_linha.place(x=100, y=20)

# Salário Bruto 
l_nome = Label(frameBaixo_P, text="Salário Bruto", compound=LEFT, padx=5, anchor=NW,
                  font=('Arial', 10), bg=cor_fundo_1, fg=cor_fundo_2)
l_nome.place(x=20, y=40)

app_salario = Label(frameBaixo_P, compound=LEFT, padx=5, anchor=NW,
                  font=('Arial', 10, 'bold'), bg=cor_fundo_1, fg=cor_fundo_2)
app_salario.place(x=150, y=40)

# Horas Extras 
l_nome = Label(frameBaixo_P, text="Horas Extras", compound=LEFT, padx=5, anchor=NW,
                  font=('Arial', 10), bg=cor_fundo_1, fg=cor_fundo_2)
l_nome.place(x=20, y=60)

app_horas = Label(frameBaixo_P, compound=LEFT, padx=5, anchor=NW,
                  font=('Arial', 10, 'bold'), bg=cor_fundo_1, fg=cor_fundo_2)
app_horas.place(x=150, y=60)

app_label = Label(frameBaixo_D, text="Descontos", compound=LEFT, padx=5, anchor=NW,
                  font=('Arial', 13), bg=cor_fundo_1, fg=cor_0)
app_label.place(x=10, y=7)

app_linha = Label(frameBaixo_D, width=360, anchor=NW, font=('Verdana', 1), bg=cor_0)
app_linha.place(x=100, y=18)
app_linha = Label(frameBaixo_D, width=360, anchor=NW, font=('Verdana', 1), bg=cor_fundo_1)
app_linha.place(x=100, y=20)

# INSS 
l_nome = Label(frameBaixo_D, text="INSS", compound=LEFT, padx=5, anchor=NW,
                  font=('Arial', 10), bg=cor_fundo_1, fg=cor_fundo_2)
l_nome.place(x=20, y=40)
app_inss = Label(frameBaixo_D, compound=LEFT, padx=5, anchor=NW,
                  font=('Arial', 10, 'bold'), bg=cor_fundo_1, fg=cor_fundo_2)
app_inss.place(x=150, y=40)

# IRRF 
l_nome = Label(frameBaixo_D, text="IRRF", compound=LEFT, padx=5, anchor=NW,
                  font=('Arial', 10), bg=cor_fundo_1, fg=cor_fundo_2)
l_nome.place(x=20, y=60)
app_irrf = Label(frameBaixo_D, compound=LEFT, padx=5, anchor=NW,
                  font=('Arial', 10, 'bold'), bg=cor_fundo_1, fg=cor_fundo_2)
app_irrf.place(x=150, y=60)

l_nome = Label(frameBaixo_S, text="Líquido a receber", compound=LEFT, padx=5, anchor=NW,
                  font=('Arial', 13), bg=cor_fundo_1, fg=cor_fundo_2)
l_nome.place(x=20, y=7)
app_linha = Label(frameBaixo_S, width=300, anchor=NW, font=('Verdana', 1), bg=cor_0)
app_linha.place(x=160, y=18)
app_linha = Label(frameBaixo_S, width=300, anchor=NW, font=('Verdana', 1), bg=cor_fundo_1)
app_linha.place(x=160, y=20)

app_salario_receber = Label(frameBaixo_S, width=18, text=format_currency(0), compound=LEFT, padx=5, anchor=E,
                  font=('Arial', 20, 'bold'), bg=cor_fundo_1, fg=cor_fundo_2)
app_salario_receber.place(x=150, y=40)

# Menu --------------------------------------------------------------------------------
# configurando o frame do menu para ter 3 colunas
frameMenu.columnconfigure((0,1,2), weight=1)

b_folha_pagamento = Button(frameMenu, command=calcular, anchor=NW, text='Calcular', bg=cor_letra, fg=cor_fundo_1, font=('Ivy', 10), overrelief=RIDGE, relief=GROOVE)
b_folha_pagamento.grid(row=0,column=0, sticky=NSEW, padx=5, pady=6)

b_gerar_pdf = Button(frameMenu, command=gerar_pdf, anchor=NW, text='Gerar PDF', bg=cor_letra, fg=cor_fundo_1, font=('Ivy', 10), overrelief=RIDGE, relief=GROOVE)
b_gerar_pdf.grid(row=0,column=1, sticky=NSEW, padx=5, pady=6)

# botão para limpar os campos
b_limpar = Button(frameMenu, command=limpar_campos, anchor=NW, text='Limpar', bg=cor_letra, fg=cor_fundo_1, font=('Ivy', 10), overrelief=RIDGE, relief=GROOVE)
b_limpar.grid(row=0,column=2, sticky=NSEW, padx=5, pady=6)

janela.mainloop()
