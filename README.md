# Projeto WebScrapingMl 🤖

## Web Scraping Inteligente com Python e Selenium

### Responsável pelo Projeto:

* **Vitor Vitoriano** ([GitHub](https://github.com/Vitor-Vitoriano))
    *(https://www.linkedin.com/in/vitor-vitoriano-20921b327/)*

---

## 📂 Instruções do Projeto:

### 1. Ambiente de Desenvolvimento:

* Utilize **Python 3.x**.
* É altamente recomendado o uso de um ambiente virtual (venv) para isolar as dependências.
* Necessário ter o **ChromeDriver** (ou outro driver de navegador) configurado e compatível com a sua versão do Chrome, ou configurado para ser baixado automaticamente pelo Selenium.

### 2. Configuração do Projeto:

* **Clonar o repositório:**
    ```bash
    git clone [https://github.com/Vitor-Vitoriano/WebScrapingMl](https://github.com/Vitor-Vitoriano/WebScrapingMl)
    cd WebScrapingMl
    ```
* **Instalar as dependências:**
    * Crie e ative o ambiente virtual (Exemplo para Linux/macOS):
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```
    * Instale os pacotes necessários:
        ```bash
        # Assumindo que você criou um arquivo requirements.txt com as dependências
        pip install -r requirements.txt 
        # Alternativamente, instale as principais bibliotecas:
        # pip install selenium beautifulsoup4 pandas
        ```
* **Execução do Script:**
    * Rode o script Python no terminal:
        ```bash
        python ScrapingMl.py
        ```
    * O script irá iniciar o navegador, coletar os dados e gerar um arquivo CSV na pasta raiz.

---

## 💡 Benefícios do Projeto:

* **Coleta Automatizada de Dados:** Demonstra a capacidade de extrair grandes volumes de dados de páginas dinâmicas (renderizadas com JavaScript) de forma eficiente.
* **Análise de Mercado:** O script é focado em coletar ofertas (desconto > 15%), gerando uma base de dados valiosa para análise de preços e oportunidades.
* **Proficiência em Ferramentas:** Uso de **Selenium** para automação de navegador e **Pandas** para tratamento e exportação de dados estruturados, habilidades cruciais em ciência de dados e engenharia de software.

---

## 🛠️ Tecnologias utilizadas:

| Categoria | Tecnologia |
| :--- | :--- |
| **Linguagem** | Python |
| **Web Scraping** | Selenium (Navegação/Automação) |
| **Parsing HTML** | BeautifulSoup |
| **Manipulação de Dados**| Pandas |
| **Output** | CSV |
