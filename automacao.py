import pyautogui
import pandas as pd
import time

pyautogui.PAUSE = 3
Link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
Email = "pythonimpressionador@gmail.com"
Pass = "Deusèfiel"

#PASSO #1  ENTRA NO SISTEMA DE EMPRESA
pyautogui.hotkey("win")
print("apertei win")
pyautogui.write("Edge")
print("entrei no Edge")
pyautogui.hotkey("enter")

pyautogui.write(Link)
pyautogui.hotkey("enter")
time.sleep(3)
#PASSO #2  FAZER LOGIN

pyautogui.click(x=516, y=375)
pyautogui.write(Email)
pyautogui.hotkey("tab")
pyautogui.write(Pass)
time.sleep(0.3)
pyautogui.hotkey("enter")

#PASSO #3 ABRIR A BASE DE DADOS

tabela = pd.read_csv("produtos.csv")

#PASSO #4 CADASTRAR 1 PRODUTO
for linha in tabela.index:
  pyautogui.click(x=560, y=247)
  codigo = tabela.loc[linha, "codigo"]
  pyautogui.write(str(codigo))
  pyautogui.hotkey("tab")
  pyautogui.write(str(tabela.loc[linha, "marca"]))
  pyautogui.hotkey("tab")
  pyautogui.write(str(tabela.loc[linha, "tipo"]))
  pyautogui.hotkey("tab")
  pyautogui.write(str(tabela.loc[linha, "categoria"]))
  pyautogui.hotkey("tab")
  pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))
  pyautogui.hotkey("tab")
  pyautogui.write(str(tabela.loc[linha, "custo"]))
  pyautogui.hotkey("tab")
  obs = tabela.loc[linha, "obs"]
  if not pd.isna(obs):
    pyautogui.write(str(tabela.loc[linha, "obs"]))
  pyautogui.hotkey("tab")
  pyautogui.hotkey("enter")
  pyautogui.scroll(5000)

