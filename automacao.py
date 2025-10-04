from selenium import webdriver
#configuração inicial com selenium sempre igual
#aqui é um tratamento de situação, ou seja, se não tiver o chromedriver instalado, ele baixa e instala
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options #aqui ele evita que o programa encerre a página

# configurar para não fechar o navegador
options = Options()
options.add_experimental_option("detach", True)

serviço = Service(ChromeDriverManager().install()) #ela está instalando o chromedriver correspondente a versão atual do navegador

navegador = webdriver.Chrome(service = serviço, options=options) #aqui ele está chamando o chromedriver e configura para não fechar a página

#entrar em um link especifico da internet
navegador.get("https://www.youtube.com/")

#passo 2: identificar campo de pesquisa para digitar algo

navegador.find_element('xpath', '//*[@id="center"]/yt-searchbox/div[1]/form/input').send_keys("Hashtag programação")
#passo 3: clicar no botão de pesquisa
navegador.find_element('xpath', '//*[@id="center"]/yt-searchbox/button/span/span/div').click()
