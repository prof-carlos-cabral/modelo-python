# Ambiente de Desenvolvimento — Python

Repositório modelo para disciplinas que utilizam **Python** (versão **3.15**), com **`uv`**, **Pylance**, **Ruff**, depurador e ferramentas de visualização já configurados.

## 1. Como criar sua cópia

1. No topo desta página, clique em **Use this template** e selecione **Create a new repository**.
2. Escolha um nome para o repositório (ex.: `projeto-seu-nome`) e defina a visibilidade conforme orientação da aula.
3. Em **Configuration**, selecione **Choose hash algorithm: SHA-256** e clique em **Create repository**.

## 2. Como abrir no GitHub Codespaces

1. No seu novo repositório, clique no botão verde **Code**.
2. Selecione a aba **Codespaces** e clique em **Create codespace on master** (mantenha a máquina padrão de **2 cores**).
3. Aguarde a inicialização do contêiner (o editor abrirá em português com todas as extensões ativas).

## 3. Aplicar o perfil do editor

Para padronizar a interface do editor, importe o perfil na primeira abertura do Codespace:

1. Pressione `F1` (ou `Ctrl+Shift+P`) para abrir a Paleta de Comandos.
2. Execute **Perfis: Importar Perfil...** (`Profiles: Import Profile...`).
3. Clique em **Selecionar Arquivo...**, escolha `python-aula.code-profile` na raiz do projeto e confirme em **Importar** (em seguida, clique em **Criar** para ativar o perfil).

## 4. Execução e comandos principais

* **Botão Play (`▶`)** (canto superior direito do editor): Executa o arquivo Python aberto no terminal.
* **`F5`**: Inicia o depurador no arquivo Python aberto.
* **Executar um arquivo pelo terminal:**
  ```bash
  uv run src/main.py
  ```
* **Instalar uma biblioteca externa:**
  ```bash
  uv add nome-da-biblioteca
  ```

## 5. Como economizar horas e desligar a máquina

* **Reduzir o desligamento automático para 5 minutos (faça uma única vez na sua conta):** Acesse [github.com/settings/codespaces](https://github.com/settings/codespaces), localize **Default idle timeout**, altere de `30` para **`5`** minutos e clique em **Save**.
* **Desligar imediatamente ao terminar a aula:** Clique no botão azul **`>< Codespaces`** no canto inferior esquerdo do editor e selecione **Stop Current Codespace** (seus arquivos salvos continuam preservados para a próxima aula).
