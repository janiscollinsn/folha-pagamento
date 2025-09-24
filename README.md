# Automação de Folha de Pagamento

Este projeto tem como objetivo automatizar o cálculo de folha de pagamento e a emissão de holerites em **PDF**, de forma simples e prática.  
A aplicação foi desenvolvida em **Python**, com interface gráfica feita em **Tkinter** e geração de relatórios utilizando a biblioteca **ReportLab**.

---

## Funcionalidades

- Cálculo automático de:
  - INSS
  - IRRF
  - Horas extras
  - Salário líquido a receber
- Validação de CPF
- Interface gráfica intuitiva
- Geração de **holerite em PDF** com logotipo da empresa e informações formatadas
- Opção de limpar e recalcular os dados facilmente

---

## Estrutura do Projeto

AUTOMACAO-FOLHA-PAGAMENTO/
│── gui.py # Interface gráfica e geração de PDF
│── main_code.py # Funções de cálculo (INSS, IRRF, horas extras)
│── logotipo-empresa.png # Logotipo utilizado nos relatórios
│── .gitignore # Arquivos ignorados no versionamento

Obs: Arquivos de exemplo contendo dados pessoais foram **ignorados** do versionamento por questões de privacidade.

## Pré-requisitos

- **Python 3.10+**
- Bibliotecas:
  - `tkinter` (nativo do Python)
  - `reportlab`

- Instalação do ReportLab:
- pip install reportlab


## Como executar 
git clone https://github.com/janiscollinsn/folha-pagamento.git
cd folha-pagamento

python gui.py