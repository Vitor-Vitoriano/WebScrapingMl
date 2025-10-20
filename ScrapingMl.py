import requests as req
from bs4 import BeautifulSoup
import re 
import pandas as pd
import time 

# Definição do User-Agent para simular um navegador e evitar bloqueios
HEADERS = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}

# --- REQUISIÇÃO INICIAL E PARSING ---
site = req.get('https://www.mercadolivre.com.br/ofertas', headers=HEADERS, allow_redirects=True) 

if site.status_code != 200:
    print(f"ERRO: Falha na requisição inicial com Status Code {site.status_code}.")
    print("O script será interrompido.")
    exit()

soup = BeautifulSoup(site.content, 'html.parser')

# A seção de contagem de produtos costuma ser problemática. Vamos manter o código, mas não é o foco do erro atual.
element = soup.find('p', class_='results-quantity')

if element:
    qtd_products_text = element.get_text().strip()
    match_num = re.search(r'(\d[\d\.]*)', qtd_products_text) 
    
    if match_num:
        qtd_total_produtos = match_num.group(1).replace('.', '')
        print(f"Total de produtos encontrado (aproximado): {qtd_total_produtos}")
    else:
        print("A quantidade total de produtos não pôde ser extraída do texto.")
else:
    print("AVISO: Elemento de contagem não encontrado. Usando valor padrão.")

# --- PREPARAÇÃO DO DATAFRAME E INÍCIO DO LOOP ---

dic_products = {'title':[], 'preco':[], 'discount':[]}

# Itera pelas páginas, buscando 20 páginas
for i in range(1, 20 + 1):
    # --- NOVO: USANDO A URL COM CONTAINER_ID NOVAMENTE PARA MAIOR CONSISTÊNCIA ---
    # Este é o formato que tem o 'container_id' que pode ser mais estável para a lista de ofertas.
    url_pag = f'https://www.mercadolivre.com.br/ofertas?container_id=MLB779362&page={i}'
    print(f"\n--- Buscando página {i} ---")

    try:
        site = req.get(url_pag, headers=HEADERS, timeout=10)
    except req.exceptions.RequestException as e:
        print(f"ERRO DE REQUISIÇÃO na página {i}: {e}")
        continue
        
    if site.status_code != 200:
        print(f"AVISO: Pulando página {i}. Status Code: {site.status_code}")
        continue 
    
    soup = BeautifulSoup(site.content, 'html.parser')
    
    # --- ALTERAÇÃO PRINCIPAL: SELETOR MAIS AGRESSIVO E GENÉRICO ---
    # Buscamos por qualquer 'li' ou 'div' que contenha a classe 'promotion-item__container' ou 'ui-list__item'
    
    # Tenta o seletor mais genérico para os itens da lista
    products = soup.find_all(['li', 'div'], class_=re.compile(r'(promotion-item__container|ui-list__item|ui-list-item-container)'))
    
    if not products:
         print(f"AVISO: Nenhum produto encontrado na página {i}. O seletor pode ter mudado.")
         time.sleep(1) 
         continue

    print(f"Produtos encontrados nesta página: {len(products)}")

    for product in products:
        
        # O BLOCO DE EXTRAÇÃO DE DADOS AGORA É MAIS FLEXÍVEL NA BUSCA PELO PREÇO E TÍTULO
        
        # 1. Tenta encontrar o Desconto
        discount_p = product.find('span', class_=re.compile('andes-money-amount__discount'))
        
        if discount_p:
            match = re.search(r'\d+', discount_p.text)
            
            if match:
                discount = int(match.group())
                
                # Seu filtro: Descontos maiores que 15%
                if discount > 15:
                    
                    try:
                        # Título: Busca por qualquer tag p, h2 ou h3 que tenha a palavra 'title' na classe
                        title_element = product.find(['p', 'h2', 'h3'], class_=re.compile('title'))
                        title = title_element.get_text().strip() if title_element else "Título não encontrado"
                        
                        # Preço: Busca por qualquer 'span' que contenha a palavra 'fraction' na classe (parte inteira do preço)
                        price_element = product.find('span', class_=re.compile('fraction'))
                        preco = price_element.get_text().strip() if price_element else "Preço não encontrado"
                        
                        discount_text = discount_p.get_text().strip()
                        
                        # --- COLETA E ARMAZENAMENTO DE DADOS ---
                        print(f"Desconto: {discount_text} | {title} | R$ {preco}")
                        
                        dic_products['title'].append(title)
                        dic_products['preco'].append(preco)
                        dic_products['discount'].append(discount_text)
                        
                    except Exception as e:
                        # Este except captura qualquer falha de extração (como NoneType) e continua
                        print(f"AVISO: Erro de extração de dados em um produto (Erro: {e}). Pulando este item.")
                        continue
        
    # Adiciona um pequeno delay para ser educado com o servidor
    time.sleep(1)


# --- SALVAMENTO FINAL DO DATAFRAME ---
print("-" * 50)
total_coletado = len(dic_products['title'])
print(f"Extração concluída. Total de itens coletados: {total_coletado}")

if total_coletado > 0:
    df = pd.DataFrame(dic_products)
    
    # --- MUDANÇA NO CAMINHO DO WINDOWS (PREVINE SYNTAX ERROR) ---
    output_path = 'C:/users/Vitor/Downloads/Ofertas_Mercado_Livre.csv'

    try:
        df.to_csv(output_path, encoding='utf-8', sep=';', index=False)
        print(f"Arquivo salvo com sucesso em: {output_path}")
    except Exception as e:
        print(f"ERRO ao salvar o arquivo: {e}")
        # Mensagem de erro também usa barras normais
        print("Verifique se o caminho C:/users/Vitor/Downloads/ é válido e se o arquivo não está aberto.")
else:
    print("Nenhum produto com desconto > 15% foi encontrado para salvar.")
