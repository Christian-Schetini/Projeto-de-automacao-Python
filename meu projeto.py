import pyautogui
import pandas
import time

#1: abrir navegador

pyautogui.PAUSE = 2
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
pyautogui.write(link)
pyautogui.press("enter")
time.sleep(8)

#2: fazer loguin

pyautogui.PAUSE = 1

pyautogui.click(x=711, y=379)
pyautogui.write("meu login")
pyautogui.press("tab")
pyautogui.write("minha senha legal")
pyautogui.press("tab")
pyautogui.press("enter")



tabela = pandas.read_csv("produtos.csv")

for linha in tabela.index:

    #digitar primeiro código
    pyautogui.click(705, y=258)

    #codigo
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab")

    #marca
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")

    #tipo
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo )
    pyautogui.press("tab")

    #categoria
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")

    #preco_unitario
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")

    #custo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

    #obs
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab")

    pyautogui.press("enter")

    pyautogui.scroll(5000)


#3: acessar base de dados

tabela = pandas.read_csv("produtos.csv")


#4: preencher site com a tabela




# TÁ PERFEITIN KKKKKKKKKKKK


