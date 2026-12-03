
# Restaurante do Otto 🐾

## 1. Identificação do projeto

- **Disciplina:** Introdução ao Desenvolvimento Web
- **Projeto:** Restaurante do Otto
- **Grupo:** Eduardo Saldumbides

### Divisão de tarefas

O trabalho foi desenvolvido individualmente pelo aluno, responsável por todas as etapas de planejamento, desenvolvimento front-end e back-end, integração com o banco de dados, testes e documentação da aplicação.

## 2. Descrição da aplicação

O Restaurante do Otto é uma aplicação web desenvolvida para um restaurante fictício, com o objetivo de apresentar seu estabelecimento, disponibilizar seu cardápio, permitir candidatura de colaboradores e permitir que os clientes realizem solicitações de reservas por meio de um formulário.

O projeto foi desenvolvido para aplicar os conhecimentos adquiridos durante a disciplina de Introdução ao Desenvolvimento Web.

### Tecnologias utilizadas

- HTML5;
- CSS3;
- JavaScript;
- Bootstrap 5;
- Python;
- Flask;
- SQLite;


## 3. Organização da aplicação

O projeto está organizado em diretórios e arquivos que separam as responsabilidades da aplicação, facilitando sua manutenção e compreensão.

### 3.1. Estrutura de diretórios e arquivos

    dev-web-intro/
    ├── DevWeb Intro/
    │   ├── __pycache__/
    │   ├── instance/
    │   │   └── restaurante.db
    │   ├── logs/
    │   │   └── app.log
    │   ├── static/
    │   │   ├── estilo.css
    │   │   └── validacao.js
    │   ├── templates/
    │   │   ├── formreservas.html
    │   │   ├── index.html
    │   │   ├── menu.html
    │   │   ├── sobrenos.html
    │   │   └── trabalheconosco.html
    │   ├── app.py
    │   ├── form.py
    │   ├── models.py
    │   ├── pratos.py
    │   └── requirements.txt
    └── README.md

### 3.2. Diretórios

| Diretório | Descrição |
| --- | --- |
| `__pycache__/` | Armazena arquivos de bytecode gerados automaticamente pelo Python. |
| `instance/` | Armazena o banco de dados local da aplicação. |
| `logs/` | Armazena os registros de execução da aplicação. |
| `static/` | Contém os arquivos estáticos responsáveis pela estilização e interatividade do site. |
| `templates/` | Contém os arquivos HTML responsáveis pela estrutura e apresentação das páginas da aplicação. |

### 3.3. Arquivos principais

| Arquivo | Descrição |
| --- | --- |
| `app.py` | Arquivo principal da aplicação, responsável pela inicialização do Flask, gerenciamento das rotas e integração entre os componentes do sistema. |
| `form.py` | Responsável pela definição dos formulários e suas regras de validação. |
| `models.py` | Responsável pela definição dos modelos e estruturas do banco de dados. |
| `pratos.py` | Responsável pela organização dos dados dos pratos apresentados no cardápio. |
| `requirements.txt` | Lista as dependências necessárias para a instalação e execução da aplicação. |
| `README.md` | Documentação do projeto. |

### 3.4. Arquivos estáticos (static)

| Arquivo | Descrição |
| --- | --- |
| `estilo.css` | Responsável pela estilização, organização visual e identidade do site. |
| `validacao.js` | Responsável pela validação de informações e interações realizadas no navegador. |

### 3.5. Páginas da aplicação (templates)

| Arquivo | Descrição |
| --- | --- |
| `index.html` | Página inicial do Restaurante do Otto. |
| `menu.html` | Página responsável pela apresentação do cardápio do restaurante. |
| `sobrenos.html` | Página destinada à apresentação da história e identidade do restaurante. |
| `formreservas.html` | Página que disponibiliza o formulário de solicitação de reservas. |
| `trabalheconosco.html` | Página destinada aos usuários interessados em oportunidades de trabalho no restaurante. |

### 3.6. Banco de dados (instance)

| Arquivo | Descrição |
| --- | --- |
| `restaurante.db` | Banco de dados SQLite utilizado para o armazenamento e gerenciamento das informações persistidas pela aplicação. |

### 3.7. Registros de execução (logs)

| Arquivo | Descrição |
| --- | --- |
| `app.log` | Arquivo responsável pelo armazenamento dos registros de execução da aplicação, auxiliando no monitoramento e na identificação de possíveis erros. |

### 3.8. Ambiente virtual

Durante o desenvolvimento, foi utilizado um ambiente virtual Python (`.venv`), responsável pelo isolamento das dependências do projeto em relação às demais instalações do sistema operacional.

O ambiente virtual é mantido localmente, mas também está presente nesse repositório.

## 4. Guia do usuário

### 4.1. Instalação e execução

Para executar a aplicação localmente, é necessário possuir o Python e o pip instalados no computador.

1. Clone ou faça o download do repositório pelo GitHub.

2. Acesse a pasta do projeto pelo terminal:

       cd "DevWeb Intro"

3. Instale as dependências necessárias:

       pip install -r requirements.txt

4. Execute a aplicação:

       python app.py

5. Acesse o endereço padrão do Flask pelo navegador:

       http://127.0.0.1:5000

### 4.2. Página inicial

Apresenta o Restaurante do Otto e permite que o usuário navegue pelas demais páginas da aplicação por meio do menu de navegação.

### 4.3. Sobre nós

Apresenta a história, a proposta e a identidade do restaurante.

### 4.4. Cardápio

Permite que o usuário consulte os pratos disponibilizados pelo restaurante e informações sobre ingredientes e valores.

### 4.5. Reservas

Para realizar uma solicitação de reserva, o usuário deverá:

1. Acessar a página de reservas;
2. Preencher os campos obrigatórios do formulário;
3. Informar os dados necessários para a reserva;
4. Enviar a solicitação.

As informações são validadas pela aplicação e, quando válidas, armazenadas no banco de dados.

### 4.6. Trabalhe Conosco

Nesta página, o usuário pode acessar a área destinada a oportunidades de trabalho no Restaurante do Otto.

## 5. Considerações finais

O desenvolvimento deste projeto permitiu a aplicação prática dos conceitos estudados durante a disciplina de Introdução ao Desenvolvimento Web, desde a construção de interfaces, o desenvolvimento front-end e back-end, a validação de formulários até a integração com banco de dados.

---
