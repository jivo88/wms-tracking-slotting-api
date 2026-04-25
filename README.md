# WMS Tracking Slotting API

## Descrição

API backend desenvolvida para simular operações logísticas de um Centro de Distribuição, inspirada no sistema WMS utilizado no CD. Sua aplicabilidade é voltada ao controle de movimentação interna de mercadorias entre centros de distribuição, considerando o transporte de caixas padrão.

Foi implementada uma lógica de sugestão de endereçamento, direcionando produtos de alto giro para áreas próximas à expedição, com o objetivo de agilizar o processo de separação e envio.

O sistema controla o fluxo de produtos desde o recebimento até a expedição, garantindo a rastreabilidade dos lotes e sugerindo automaticamente o endereço de armazenagem com base em regras de negócio.

---

## Tecnologias utilizadas

* Python
* FastAPI
* PostgreSQL
* SQLAlchemy
* Docker

---

## Como rodar o projeto

### 1. Clonar o repositório

git clone https://github.com/jivo88/wms-tracking-slotting-api.git
cd wms-tracking-slotting-api

---

### 2. Criar ambiente virtual

python -m venv venv

Ativar:

Windows:
venv\Scripts\activate

Linux/Mac:
source venv/bin/activate

---

### 3. Instalar dependências

pip install -r requirements.txt

---

### 4. Subir banco com Docker

docker-compose up -d

---

### 5. Criar tabelas

python -m src.database.create_tables

---

### 6. Rodar a aplicação

uvicorn src.main:app --reload

---

### 7. Acessar documentação

http://localhost:8000/docs

---

## Funcionalidades principais

### Cadastro de produtos

* Criação e validação de produtos
* Controle de tipo e giro

### Recebimento de mercadorias

* Criação automática de lote
* Registro de entrada no estoque
* Sugestão de endereçamento com base no giro do produto

### Slotting (endereçamento inteligente)

Sugestão automática baseada em:

* Tipo do produto (normal, termolábil, controlado)
* Giro (alto, médio, baixo)

### Movimentações

Controle das etapas logísticas:

* recebimento
* armazenagem
* separação
* expedição

Validação da sequência correta das operações

### Rastreabilidade de lote

GET /rastreabilidade/{lote_id}

Retorna o histórico completo do lote.

---

## Regras de negócio

* Produtos termolábeis são direcionados para área refrigerada
* Produtos controlados são direcionados para área restrita
* Produtos de alto giro são posicionados próximos à expedição, considerando saídas de caixas padrão
* Não é permitido expedir um lote sem separação prévia
* Movimentações seguem a ordem lógica do processo logístico

---

## Estrutura do projeto

src/

* controllers/ → endpoints da API
* services/ → regras de negócio
* repositories/ → acesso ao banco
* models/ → entidades do banco
* schemas/ → validação de dados
* database/ → conexão com banco

---

## Testes

Os endpoints podem ser testados através da interface interativa do FastAPI:

http://localhost:8000/docs

Fluxo recomendado para validação:

1. Criar produto
2. Realizar recebimento
3. Executar movimentações (armazenagem, separação, expedição)
4. Consultar rastreabilidade do lote

---

## Exemplo de validação

A API valida automaticamente os dados de entrada.

Exemplo de erro ao enviar um tipo de movimentação inválido:

{
"detail": "Input should be 'recebimento', 'armazenagem', 'separacao' or 'expedicao'"
}

---

## Observações

O projeto utiliza validação automática via Pydantic para garantir consistência dos dados e evitar entradas inválidas.

---

## Objetivo

Atender aos requisitos do desafio técnico backend, demonstrando:

* Criação de API REST
* Validação e processamento de dados
* Persistência em banco de dados
* Organização em camadas
* Aplicação das regras de negócio

---

## Diferenciais

* Simulação de fluxo real de um Centro de Distribuição sem separação unitária de produtos
* Implementação de lógica de slotting
* Rastreabilidade completa de lotes
* Validação de regras de fluxo logístico
* Estrutura organizada e escalável

---

## Status

Projeto finalizado para avaliação técnica.
