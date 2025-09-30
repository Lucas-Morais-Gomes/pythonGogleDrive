import os.path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ['https://www.googleapis.com/auth/drive.file']

def upload_to_drive(file_path, mime_type='application/zip'):
    if not os.path.exists(file_path):
        print(f"Erro: Arquivo '{file_path}' nao encontrado.")
        return

    creds = None
    token_path = 'token.json'
    
    if os.path.exists(token_path):
        creds = Credentials.from_authorized_user_file(token_path, SCOPES)
    
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            
            creds.refresh(Request())
        else:
            
            print("Autorização necessária. Siga as instruções no navegador.")
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=8081)

    with open(token_path, 'w') as token:
        token.write(creds.to_json())

    service = build('drive', 'v3', credentials=creds)
    
    file_metadata = {'name': os.path.basename(file_path)}
    media = MediaFileUpload(file_path, mimetype=mime_type)
    
    try:
        file = service.files().create(
            body=file_metadata,
            media_body=media,
            fields='id, name, webViewLink' 
        ).execute()

        print('\n--- Sucesso no Upload ---')
        print(f'Arquivo enviado: {file["name"]}')
        print(f'ID do arquivo: {file["id"]}')
        print(f'Link de visualização: {file["webViewLink"]}')
        print('------------------------\n')

    except Exception as e:
        print("Erro ao enviar o arquivo:", e)

if __name__ == '__main__':

    test_file_name = 'test_upload.txt'
    if not os.path.exists(test_file_name):
        try:
            with open(test_file_name, 'w') as f:
                f.write("Este é um arquivo de teste para o upload no Google Drive.")
            print(f"Arquivo de teste '{test_file_name}' criado para upload.")
        except Exception as e:
            print(f"Não foi possível criar o arquivo de teste: {e}")
    
    upload_to_drive(test_file_name, mime_type='text/plain')