# 🔎 Automação de Pesquisa no YouTube com Python e Selenium

##🤖 Um robozinho programador que faz o trabalho chato por mim: pesquisar vídeos de programação no YouTube!

Bem-vindo! Este projeto é uma demonstração prática de automação web, desenvolvida para ilustrar como controlar um navegador e interagir com elementos de uma página, como campos de formulário e botões.

## ✨ Sobre o Projeto

O objetivo deste script é simples: automatizar o processo de pesquisar por "Hashtag Programação" no YouTube. Embora seja uma tarefa básica, ela cobre os passos fundamentais de qualquer projeto de automação web e serve como um excelente ponto de partida para estudos em Selenium e web scraping.

---

## 💻 Funcionalidades Detalhadas

- **Gerenciamento de Driver:** Utiliza a biblioteca `webdriver-manager` para baixar e configurar automaticamente a versão correta do ChromeDriver, evitando conflitos de versão.
- **Navegação:** Abre uma instância do Google Chrome e navega diretamente para `https://www.youtube.com/`.
- **Interação com Elementos:**
    - Identifica o campo de pesquisa (`input`) através do seu XPath.
    - Digita o texto "Hashtag Programação" no campo.
    - Localiza e clica no botão de busca para submeter o formulário.
- **Prevenção de Fechamento:** O navegador permanece aberto após a execução do script para que os resultados possam ser visualizados.

## 🚀 Como Rodar Localmente

Siga os passos abaixo para ver o robô em ação na sua máquina.

### Pré-requisitos

- [Python 3](https://www.python.org/downloads/) instalado.
- [Google Chrome](https://www.google.com/chrome/) instalado.

### Guia de Instalação

1.  **Clone o repositório:**
    ```sh
    git clone [https://github.com/SEU-USUARIO/NOME-DO-REPOSITORIO.git](https://github.com/SEU-USUARIO/NOME-DO-REPOSITORIO.git)
    ```
2.  **Navegue até o diretório do projeto:**
    ```sh
    cd NOME-DO-REPOSITORIO
    ```
3.  **(Opcional, mas recomendado) Crie um ambiente virtual:**
    ```sh
    python -m venv venv
    source venv/bin/activate  # No Windows: venv\Scripts\activate
    ```
4.  **Instale as bibliotecas a partir do arquivo `requirements.txt`:**
    ```sh
    pip install -r requirements.txt
    ```
    *(**Nota:** Para isso funcionar, crie um arquivo chamado `requirements.txt` com o seguinte conteúdo):*
    ```
    selenium
    webdriver-manager
    ```
5.  **Execute o script:**
    ```sh
    python aprendendo.py
    ```

---

## 🔧 Ferramentas e Bibliotecas

Abaixo estão as principais tecnologias que tornam este projeto possível:

- ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
- ![Selenium](https://img.shields.io/badge/Selenium-43B02A?style=for-the-badge&logo=selenium&logoColor=white)

---
Desenvolvido por **[Seu Nome Aqui]**.
