#@title 📊 Processador de Relatório de Efetivo
#@markdown Clique no botão de "Play" (▶️) à esquerda para iniciar a ferramenta.
#@markdown Em seguida, siga as instruções que aparecerão abaixo.

# ==============================================================================
# CÉLULA 1: INSTALAÇÃO E CONFIGURAÇÃO
# ==============================================================================
# Instala as bibliotecas necessárias de forma silenciosa
!pip install gspread google-auth-oauthlib gspread-dataframe -q

import gspread
from google.colab import auth
import ipywidgets as widgets
from IPython.display import display, clear_output
import pandas as pd
from datetime import datetime

# ==============================================================================
# CÉLULA 2: AUTENTICAÇÃO E LÓGICA PRINCIPAL
# ==============================================================================
try:
    # Autentica o usuário e autoriza o gspread
    auth.authenticate_user()
    from google.auth import default
    creds, _ = default()
    gc = gspread.authorize(creds)

    # Pega a lista de todas as planilhas que o usuário tem acesso
    spreadsheet_list = [ss.title for ss in gc.list_spreadsheets()]

    # --- FUNÇÃO DE PROCESSAMENTO ---
    def processar_planilha(b):
        # Limpa a saída anterior e mostra uma mensagem de status
        clear_output(wait=True)
        display(dropdown_label, dropdown, process_button) # Re-exibe os widgets
        print(f"⏳ Processando '{dropdown.value}'... Por favor, aguarde.")

        try:
            # Abre a planilha e a primeira página (sheet)
            spreadsheet = gc.open(dropdown.value)
            worksheet = spreadsheet.sheet1
            
            # Pega todos os dados da planilha
            all_data = worksheet.get_all_values()

            # Validação básica da estrutura
            if len(all_data) < 3:
                print("❌ ERRO: A planilha parece estar vazia ou não tem cabeçalho de 2 linhas.")
                return

            # Recria o DataFrame a partir dos dados brutos
            colaborador_index = [row[0] for row in all_data[2:]]
            data_values = [row[1:] for row in all_data[2:]]
            header_array = [row[1:] for row in all_data[0:2]]
            multi_header = pd.MultiIndex.from_arrays(header_array)

            df = pd.DataFrame(data_values, index=colaborador_index, columns=multi_header)
            
            df.columns.names = ['data', 'encarregado']
            df.index.name = 'colaborador'

            stacked = df.stack(level=['data', 'encarregado'], future_stack=True)

            df_long = stacked.reset_index()
            df_long.rename(columns={0: 'status'}, inplace=True)

            # --- CORREÇÃO LÓGICA ---
            # Filtra para manter apenas os presentes (valor '1' ou 'presente')
            # Converte a coluna para string e minúsculas para a comparação ser robusta
            df_long['status_lower'] = df_long['status'].astype(str).str.lower()
            filtro_presenca = (df_long['status_lower'] == '1') | (df_long['status_lower'] == 'presente')
            df_final = df_long[filtro_presenca].copy()

            # A coluna de status não é mais necessária no output final
            df_final.drop(columns=['status', 'status_lower'], inplace=True)

            df_final.sort_values(by=['encarregado', 'data', 'colaborador'], inplace=True)

            # --- SALVA O RESULTADO EM UMA NOVA PLANILHA ---
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
            output_sheet_title = f"Relatório Processado - {timestamp}"
            
            print(f"🔄 Salvando resultado em uma nova planilha chamada: '{output_sheet_title}'...")
            
            output_spreadsheet = gc.create(output_sheet_title)
            output_worksheet = output_spreadsheet.sheet1
            
            from gspread_dataframe import set_with_dataframe
            set_with_dataframe(output_worksheet, df_final)
            
            output_url = f"https://docs.google.com/spreadsheets/d/{output_spreadsheet.id}"
            print(f"\n✅ Sucesso! O relatório foi salvo.")
            print(f"🔗 Link para a nova planilha: {output_url}")

        except Exception as e:
            print(f"\n❌ Ocorreu um erro durante o processamento: {e}")
            print("Verifique se a planilha selecionada tem a mesma estrutura do arquivo CSV original.")

    # --- CRIAÇÃO DA INTERFACE GRÁFICA ---
    dropdown_label = widgets.Label("1. Escolha a planilha com o relatório diário:")
    dropdown = widgets.Dropdown(options=spreadsheet_list, description="")
    
    process_button = widgets.Button(description="2. Processar Relatório", button_style='success')
    process_button.on_click(processar_planilha)

    # Exibe os componentes da interface
    print("✅ Autenticação concluída. Ferramenta pronta para uso.")
    display(dropdown_label, dropdown, process_button)

except Exception as e:
    print(f"❌ Falha na autenticação ou inicialização. {e}")
    print("Por favor, recarregue a página e tente rodar a célula novamente.")