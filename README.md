# 📊 Processador de Relatório de Efetivo

Esta é uma ferramenta desenvolvida em Python para ser executada no ambiente do Google Colab. Ela automatiza a transformação de relatórios de presença diária, convertendo dados de uma Planilha Google de formato "largo" para um formato "longo", ideal para análise e relatórios.

A ferramenta foi projetada para ser usada por usuários sem conhecimento de programação, oferecendo uma interface gráfica simples para selecionar o arquivo de origem e gerar o relatório final como uma nova Planilha Google.

## ✨ Funcionalidades

-   **Interface Gráfica Simples:** Utiliza widgets do Colab para que o usuário apenas selecione a planilha e clique em um botão.
-   **Integração com Google Drive:** Lê dados de uma Planilha Google existente e salva o resultado em uma nova, diretamente na conta do usuário.
-   **Autenticação Segura:** Usa o sistema de autenticação padrão do Google para garantir o acesso seguro aos arquivos.
-   **Transformação de Dados:** Converte a estrutura do relatório de múltiplas colunas de data para múltiplas linhas de registro de presença.
-   **Saída Organizada:** Salva o resultado em uma nova Planilha Google, com os dados ordenados por encarregado, data и colaborador.

## 🚀 Como Usar

O script foi projetado para ser colado e executado em uma única célula de um notebook do Google Colab.

1.  **Abra o Google Colab:** Acesse [colab.research.google.com](https://colab.research.google.com) e crie um `Novo notebook`.
2.  **Copie o Código:** Copie o conteúdo do arquivo `Processador_Efetivo.py` e cole na primeira célula do notebook.
3.  **Execute a Ferramenta:** Clique no botão de "Play" (▶️) que fica à esquerda da célula de código para iniciar a ferramenta.
4.  **Permita o Acesso:** Na primeira vez que executar, o Google pedirá sua permissão para que o notebook possa acessar seus arquivos no Google Drive. Clique em **"Permitir"** e siga os passos de autenticação.
5.  **Selecione a Planilha:** Após a autenticação, uma interface simples aparecerá abaixo da célula. Selecione na lista suspensa a Planilha Google que contém o relatório de efetivo a ser processado.
6.  **Processe o Relatório:** Clique no botão verde **"Processar Relatório"**.
7.  **Acesse o Resultado:** Aguarde alguns segundos. A ferramenta irá processar os dados e salvar uma nova planilha na sua conta. O link para o novo arquivo, chamado `Relatório Processado - [Data e Hora]`, aparecerá logo abaixo do botão.

## 📋 Formato da Planilha de Entrada

Para que a ferramenta funcione corretamente, a planilha de origem deve seguir **exatamente** a seguinte estrutura:

-   A **primeira linha** deve conter as **datas** do relatório.
-   A **segunda linha** deve conter os **nomes dos encarregados** correspondentes a cada data.
-   A **primeira coluna** (coluna A) deve conter os **nomes dos colaboradores**.
-   O restante das células deve conter `presente` ou `1` para indicar a presença. Outros valores (`ausente`, `folga`, etc.) ou células vazias serão ignorados.

### Exemplo de Estrutura:

| (A) | (B) | (C) | (D) | (E) |
| :--- | :--- | :--- | :--- | :--- |
| | **9/11/25** | **9/11/25** | **9/11/25** | **9/11/25** |
| **colaborador** | **encarregado 1** | **encarregado 2** | **encarregado 3** | **encarregado 4** |
| antonio | presente | ausente | ausente | ausente |
| fernando | presente | ausente | ausente | ausente |
| alberto | folga | presente | ausente | ausente |
| julio | ausente | presente | ausente | ausente |


## 🛠️ Tecnologias Utilizadas

-   **Python**
-   **Pandas:** Para a manipulação e transformação dos dados.
-   **Google Colab:** Como ambiente de execução interativo.
-   **gspread & gspread-dataframe:** Para a integração com a API do Google Sheets.
-   **ipywidgets:** Para a criação da interface gráfica simples dentro do notebook.
