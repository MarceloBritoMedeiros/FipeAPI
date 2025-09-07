from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support import expected_conditions as EC
from time import sleep


def seletor(pp):
    for c, i in enumerate(pp):
        print(f"{c+1} - {i}")
    res = input("Escolha a opção: ")
    print(res)
    res = int(res)
    print(pp[res-1])
    return pp[res-1]

lista_meses = [
    'julho/2025',
    'junho/2025',
    'maio/2025',
    'abril/2025',
    'março/2025'
 ]

base_dados = []

service = Service(r"A:\Projects\Train\FipeAPI\geckodriver.exe")

options = Options()
# options.add_argument("--headless") 
options.add_argument('--blink-settings=imagesEnabled=false')
options.binary_location = r"C:\Program Files\Mozilla Firefox\firefox.exe"  # Altere para o caminho real do seu Firefox

driver = webdriver.Firefox(service=service, options=options)
driver.get("https://veiculos.fipe.org.br/?aspxerrorpath=/")

# Localiza o elemento pelo nome da classe
# li = driver.find_element(By.CSS_SELECTOR, ".ilustra")

wait = WebDriverWait(driver, 2)

li = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, ".ilustra"))
)

# Scrolla até a posição certa
driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", li)


# Se o WebDriverWait não funcionar, tentar isso
# wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".ilustra")))

#wait.until(lambda d: "transform" not in d.find_element(By.CSS_SELECTOR, ".ilustra").value_of_css_property("transition"))



# print(li.is_displayed())
# Clica usando JavaScript

sleep(2)

actions = ActionChains(driver)
actions.move_to_element(li).click().perform()
# driver.execute_script("arguments[0].scrollIntoView(true);", li)
# li.click()

# print("Clique")

#Primeiro
# li2 = driver.find_element(By.ID, "selectTabelaReferenciacarro_chosen")

# li2.click()
# print("Clique")

# itens = driver.find_elements(By.ID, "selectTabelaReferenciacarro_chosen")
# print(itens[0].text.split("\n")[0])
# sleep(2)

# li3 = li2.find_element(By.TAG_NAME, "input")
# li3.send_keys("julho/2025")#itens[0].text.split("\n")[0])

# primeiro_item = driver.find_element(By.ID, "selectTabelaReferenciacarro_chosen")
# print(primeiro_item.text)
# primeiro_item.click()

#Primeiro
def seleciona_drop_down(id, texto):    
    
    li2 = wait.until(EC.presence_of_element_located((By.ID, id)))
    # li2 = driver.find_element(By.ID, id)
    li2.click()   
    # sleep(2)
    
    itens = wait.until(
    lambda d: d.find_elements(By.ID, id) if len(d.find_elements(By.ID, id)) > 0 else False
)
    # itens = driver.find_elements(By.ID, id)
    lista = itens[0].text.split("\n")
    lista2 = [i.text for i in itens][0].split("\n")
    if texto=="":
        objeto = seletor(lista2)
    else:
        objeto = texto
    li3 = li2.find_element(By.TAG_NAME, "input")
    li3.send_keys(objeto)
    primeiro_item = driver.find_elements(By.CSS_SELECTOR, f"#{id} .chosen-results li")
    # print(primeiro_item[0].text)
    primeiro_item[0].click()
    
    return objeto

def main_function(mes, marca="", modelo="", ano=""):
    print(mes)
    x = seleciona_drop_down("selectTabelaReferenciacarro_chosen", mes)
    marca = seleciona_drop_down("selectMarcacarro_chosen", marca)#"Vw")
    modelo = seleciona_drop_down("selectAnoModelocarro_chosen", modelo) #"nivus co")
    ano = seleciona_drop_down("selectAnocarro_chosen", ano) #"2025")

    botao = driver.find_element(By.ID, "buttonPesquisarcarro")

    botao.click()

    tabela = driver.find_element(By.ID, "resultadoConsultacarroFiltros")

    # Pega todas as linhas do corpo da tabela
    linhas = tabela.find_elements(By.CSS_SELECTOR, "tbody tr")

    carro = {}
    # Percorre cada linha e extrai os dados das colunas
    for linha in linhas:
        colunas = linha.find_elements(By.TAG_NAME, "td")
        dados = []
        for coluna in colunas:
            paragrafo = coluna.find_element(By.TAG_NAME, "p")
            dados.append(paragrafo.text)
        # dados_dict = {dados[0]: dados[1]}
        carro[dados[0]] = dados[1]
    base_dados.append(carro)
    return x, marca, modelo, ano
    
ll = main_function(lista_meses[0])

for i in lista_meses[1:]:
    main_function(i, ll[1], ll[2], ll[3])

# sleep(2)
driver.quit()


import json

# Salvando como JSON
with open('base_dados2.json', 'w', encoding='utf-8') as f:
    json.dump(base_dados, f, ensure_ascii=False, indent=4)