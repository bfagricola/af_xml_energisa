
import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv
load_dotenv()
url_base = os.getenv("URL_BASE")
usuario = os.getenv("USER_BASE")
senha = os.getenv("PASS_BASE")
tenant_id = os.getenv("TENANT_ID")

def api_enviar_faturas():
    pasta_xmls = fr"/python_bf/yolo_xml/xml"

    if not os.path.exists(pasta_xmls):
        print(f"Erro: A pasta '{pasta_xmls}' não existe.")
        return

    # Definir os headers exatamente como no Postman
    headers = {
        'Content-Type': 'application/xml',
        'tenantId': tenant_id
    }

    arquivos = [f for f in os.listdir(pasta_xmls) if f.endswith('.xml')]

    if not arquivos:
        print(f"Nenhum arquivo .xml encontrado na pasta '{pasta_xmls}'.")
        return

    print(f"Iniciando envio de {len(arquivos)} arquivo(s)...")

    for arquivo in arquivos:
        caminho_completo = os.path.join(pasta_xmls, arquivo)
        
        try:
            # Ler o conteúdo do arquivo XML com encode utf-8
            with open(caminho_completo, 'r', encoding='utf-8') as file:
                xml_content = file.read()

            # Disparar a requisição POST com Basic Auth
            response = requests.post(
                url=url_base,
                data=xml_content.encode('utf-8'),
                headers=headers,
                auth=HTTPBasicAuth(usuario, senha),
                timeout=30
            )

   
            if response.status_code in [200, 201]:
                print(f"[SUCESSO] Arquivo {arquivo} enviado com sucesso! Status: {response.status_code}")
            else:
                print(f"[ERRO] Falha ao enviar {arquivo}. Status: {response.status_code} - Resposta: {response.text}")

        except Exception as e:
            print(f"[EXCEÇÃO] Erro ao processar o arquivo {arquivo}: {e}") 
    print("Envio de faturas concluído.")

if __name__ == "__main__":
    api_enviar_faturas()