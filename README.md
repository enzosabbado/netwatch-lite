# NetWatch Lite

**Automação de monitoramento de serviços online desenvolvida em Python, com verificação de disponibilidade, medição de latência, geração de relatórios e notificações pelo Telegram.**

---

## 1. Sobre o Projeto e Problema Resolvido

O **NetWatch Lite** é uma ferramenta de monitoramento automatizado de serviços online, desenvolvida em Python. Seu objetivo é verificar periodicamente a disponibilidade e o tempo de resposta de diferentes serviços da internet, identificando possíveis falhas de comunicação ou lentidão.

### Problema

Serviços e sistemas online podem apresentar instabilidade, lentidão ou indisponibilidade sem que seus usuários percebam imediatamente. Realizar verificações manuais e frequentes em vários serviços é uma tarefa repetitiva e pouco eficiente.

### Solução

O NetWatch Lite automatiza esse processo por meio de requisições HTTP realizadas em intervalos configuráveis.

Durante cada verificação, o sistema:
- Consulta os serviços definidos na configuração;
- Verifica os códigos de resposta HTTP;
- Mede o tempo de resposta de cada serviço;
- Valida os dados recebidos quando a resposta esperada é JSON;
- Classifica os resultados de acordo com as condições identificadas;
- Registra as informações em arquivos locais;
- Envia notificações pelo Telegram quando ocorrem mudanças relevantes no estado dos serviços.

### Ganhos práticos

- Redução da necessidade de monitoramento manual;
- Identificação mais rápida de problemas de disponibilidade;
- Acompanhamento do desempenho dos serviços por meio da latência;
- Registro organizado dos resultados das verificações;
- Recebimento de alertas diretamente pelo Telegram.

---

## 2. Arquitetura e Fluxo de Funcionamento

O projeto foi desenvolvido com uma arquitetura simples e modular, dividindo as responsabilidades entre os arquivos Python.

### Fluxo da automação

O monitoramento começa quando o usuário executa o programa. A partir desse momento, o sistema realiza verificações periódicas, seguindo o intervalo definido no arquivo de configuração.

```mermaid
flowchart TD
    A[Inicialização do NetWatch Lite] --> B[Leitura da configuração JSON]
    B --> C[Verificação periódica dos serviços]
    C --> D[Requisições HTTP]
    D --> E[Análise do código HTTP e latência]
    E --> F[Validação dos dados recebidos]
    F --> G[Classificação do resultado]
    G --> H[Geração do relatório JSON]
    G --> I[Registro no arquivo de log]
    G --> J{Mudança relevante de estado?}
    J -->|Sim| K[Envio de notificação pelo Telegram]
    J -->|Não| L[Aguardar próximo intervalo]
    K --> L
    H --> L
    I --> L
    L --> C
```

### Etapas do funcionamento

1. **Gatilho:** a automação é iniciada pelo comando `python main.py` e permanece em execução, realizando novas verificações conforme o intervalo configurado.
2. **Configuração:** o sistema carrega os serviços e os parâmetros de monitoramento do arquivo `config/services.json`.
3. **Processamento:** são realizadas requisições HTTP para consultar a disponibilidade dos serviços, medir a latência e validar as respostas.
4. **Classificação:** cada serviço recebe um estado conforme o resultado da verificação.
5. **Saída:** os resultados são armazenados em arquivos JSON e logs. Quando ocorre uma mudança de estado prevista pela lógica do sistema, uma notificação é enviada pelo Telegram.

### Estrutura dos arquivos

| Arquivo | Responsabilidade |
|---|---|
| `main.py` | Inicialização e controle do ciclo de monitoramento |
| `monitor.py` | Requisições HTTP, medição de latência e validação das respostas |
| `telegram.py` | Integração com a API do Telegram e envio de mensagens |
| `config/services.json` | Configuração dos serviços e parâmetros de monitoramento |
| `logs/latest_report.json` | Relatório da verificação mais recente |
| `logs/netwatch.log` | Registro das execuções e eventos |
| `.env` | Armazenamento das credenciais e configurações privadas |

### Classificação dos resultados

| Status | Significado |
|---|---|
| `ONLINE` | Serviço respondeu normalmente |
| `SLOW` | Serviço respondeu, mas ultrapassou o limite de latência configurado |
| `OFFLINE` | Serviço apresentou falha de comunicação ou indisponibilidade |
| `INVALID_DATA` | A resposta recebida não passou pela validação esperada |

---

## 3. Tecnologias e APIs Utilizadas

### Linguagem
- **Python:** linguagem utilizada para desenvolver toda a lógica de monitoramento e automação.

### Bibliotecas
- **Requests:** realização de requisições HTTP e comunicação com serviços externos.
- **python-dotenv:** carregamento de variáveis de ambiente armazenadas no arquivo `.env`.
- **JSON:** leitura das configurações e geração dos relatórios estruturados.
- **Time:** controle dos intervalos entre as verificações.
- **Time / perf_counter:** medição do tempo de resposta das requisições.

### Protocolos e serviços integrados
- **HTTP/HTTPS:** comunicação com os serviços monitorados.
- **Telegram Bot API:** integração responsável pelo envio de notificações.
- **GitHub API:** um dos serviços utilizados como alvo de monitoramento.
- **JSONPlaceholder:** serviço utilizado para testar requisições e validação de dados JSON.
- **Python.org:** site utilizado como outro alvo de monitoramento.

### Ferramentas
- Visual Studio Code;
- Git e GitHub;
- PowerShell;
- Telegram.

---

## 4. Pré-requisitos e Como Executar

### Pré-requisitos

Antes de executar o projeto, é necessário ter instalado:

- Python 3;
- Git;
- Visual Studio Code (recomendado);
- Uma conta no Telegram para utilizar o bot de notificações.

### 4.1. Clonar o repositório

Abra o terminal e execute:

```bash
git clone URL_DO_REPOSITORIO
```

Entre na pasta do projeto:

```bash
cd netwatch
```

> Substitua `URL_DO_REPOSITORIO` pelo endereço HTTPS do repositório público no GitHub.

### 4.2. Criar o ambiente virtual

Crie um ambiente virtual para instalar as dependências isoladamente:

```bash
py -m venv .venv
```

Ative o ambiente virtual no Windows usando PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Caso o PowerShell bloqueie a execução do script, utilize:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Depois, execute novamente o comando de ativação.

### 4.3. Instalar as dependências

Com o ambiente virtual ativado, execute:

```bash
python -m pip install -r requirements.txt
```

### 4.4. Configurar o Telegram

Para receber notificações, é necessário criar um bot no Telegram.

1. Abra o Telegram e procure por `@BotFather`.
2. Envie o comando `/newbot`.
3. Siga as instruções para definir o nome e o username do bot.
4. Copie o token gerado.
5. Abra uma conversa privada com o bot criado e envie `/start`.
6. Obtenha o Chat ID da conversa utilizando o procedimento de configuração do projeto.

### 4.5. Configurar as variáveis de ambiente

Na pasta principal do projeto, crie um arquivo chamado `.env`, utilizando o `.env.example` como referência.

Preencha com suas próprias credenciais:

```env
TELEGRAM_BOT_TOKEN=seu_token_aqui
TELEGRAM_CHAT_ID=seu_chat_id_aqui
```

**Importante:** nunca publique o arquivo `.env` no GitHub. Ele contém informações privadas. O arquivo `.gitignore` deve impedir seu envio ao repositório.

### 4.6. Configurar os serviços monitorados

Os serviços e parâmetros são definidos no arquivo:

```text
config/services.json
```

Exemplo de configuração:

```json
{
  "interval_seconds": 300,
  "timeout_seconds": 10,
  "latency_threshold_ms": 2000,
  "services": [
    {
      "name": "GitHub API",
      "url": "https://api.github.com",
      "expect_json": true,
      "json_field": "current_user_url"
    },
    {
      "name": "JSONPlaceholder",
      "url": "https://jsonplaceholder.typicode.com/posts/1",
      "expect_json": true,
      "json_field": "title"
    },
    {
      "name": "Python.org",
      "url": "https://www.python.org",
      "expect_json": false
    }
  ]
}
```

Os parâmetros permitem definir:
- `interval_seconds`: intervalo entre as verificações, em segundos.
- `timeout_seconds`: tempo máximo de espera por uma resposta.
- `latency_threshold_ms`: limite de latência em milissegundos.
- `services`: lista dos serviços que serão monitorados.

### 4.7. Executar a automação

Após concluir as configurações, execute:

```bash
python main.py
```

O NetWatch Lite iniciará o monitoramento e realizará novas verificações automaticamente, respeitando o intervalo definido no arquivo JSON.

Para interromper a execução, pressione:

```text
Ctrl + C
```

### 4.8. Consultar os resultados

Após a execução, os resultados podem ser consultados na pasta `logs`:

- `latest_report.json`: relatório com os resultados da verificação mais recente.
- `netwatch.log`: histórico de execuções e eventos registrados pelo sistema.

---

## 5. Demonstração (Resultados)

A demonstração do NetWatch Lite apresenta o funcionamento da automação, desde a consulta dos serviços até o registro dos resultados e o envio de notificações.

### 5.1. Execução do monitoramento

O programa realiza as verificações dos serviços configurados, identificando seus estados e medindo os tempos de resposta.

<!-- Substitua pelo caminho da captura de tela da execução real -->
![Execução do NetWatch Lite](docs/images/execucao-monitoramento.png)

### 5.2. Relatório JSON

Os resultados são organizados em um arquivo JSON, permitindo consultar informações da última verificação realizada.

<!-- Substitua pelo caminho da captura de tela do relatório real -->
![Relatório JSON](docs/images/relatorio-json.png)

### 5.3. Notificação pelo Telegram

Quando uma mudança relevante de estado é identificada, o bot envia uma notificação ao usuário pelo Telegram.

<!-- Substitua pelo caminho da captura de tela real da notificação -->
![Notificação do Telegram](docs/images/notificacao-telegram.png)

> **Observação:** as imagens acima são referências para a documentação. Adicione capturas de tela reais do seu projeto nos caminhos indicados para completar esta seção.

---

## 6. Melhorias Futuras (Roadmap)

Embora o NetWatch Lite já execute as funções principais de monitoramento e notificação, existem possibilidades de evolução para ampliar suas funcionalidades.

- [ ] **Dashboard Web:** desenvolver uma interface visual para acompanhar os serviços monitorados, seus estados e tempos de resposta.
- [ ] **Histórico de monitoramento:** implementar um banco de dados para armazenar todas as verificações, permitindo consultar a disponibilidade dos serviços ao longo do tempo.
- [ ] **Relatórios e estatísticas:** adicionar gráficos e indicadores de disponibilidade, latência média e quantidade de falhas por período.

---

## Autor

Desenvolvido como projeto acadêmico para a disciplina **Automação e Programabilidade em Redes**.

**Projeto:** NetWatch Lite  
**Linguagem:** Python

---

## Licença

Este projeto foi desenvolvido para fins acadêmicos e de portfólio.
