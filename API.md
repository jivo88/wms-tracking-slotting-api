# API Documentation - WMS Tracking Slotting API

## Base URL

http://localhost:8000

---

## POST /produtos

### Descrição

Cria um novo produto.

### Request

```json
{
  "nome": "Dipirona",
  "tipo": "normal",
  "giro": "alto"
}
```

### Response (200)

```json
{
  "id": 1,
  "nome": "Dipirona"
}
```

### Erros

**400 - Produto já cadastrado**

```json
{
  "detail": "Produto já cadastrado"
}
```

**400 - Tipo ou giro inválido**

```json
{
  "detail": "Tipo de produto inválido"
}
```

---

## POST /recebimentos

### Descrição

Realiza o recebimento de um produto, criando um lote e sugerindo um endereço.

### Request

```json
{
  "produto_id": 1,
  "numero_lote": "L123",
  "validade": "2026-12-01"
}
```

### Response (200)

```json
{
  "status": "sucesso",
  "dados": {
    "lote_id": 1,
    "sugestao_endereco": {
      "endereco": "1.08.0301.A",
      "descricao": "Próximo à expedição devido ao alto giro"
    }
  }
}
```

### Erros

**404 - Produto não encontrado**

```json
{
  "detail": "Produto não encontrado"
}
```

**400 - Lote já cadastrado**

```json
{
  "detail": "Lote já cadastrado"
}
```

---

## POST /movimentacoes

### Descrição

Registra uma movimentação de lote dentro do fluxo logístico.

### Tipos de movimentação

* recebimento
* armazenagem
* separacao
* expedicao

### Request

```json
{
  "lote_id": 1,
  "tipo": "armazenagem",
  "endereco": "1.01.0101.A"
}
```

### Response (200)

```json
{
  "status": "sucesso",
  "dados": {
    "id": 1,
    "tipo": "armazenagem",
    "endereco": "1.01.0101.A"
  }
}
```

### Erros

**400 - Fluxo inválido**

```json
{
  "detail": "Lote precisa ser recebido antes de armazenar"
}
```

```json
{
  "detail": "Lote precisa estar armazenado antes da separação"
}
```

```json
{
  "detail": "Lote precisa ser separado antes da expedição"
}
```

**404 - Lote não encontrado**

```json
{
  "detail": "Lote não encontrado"
}
```

---

## GET /rastreabilidade/{lote_id}

### Descrição

Retorna o histórico completo de movimentações de um lote.

### Parâmetros

* lote_id (int): ID do lote

### Request

```http
GET /rastreabilidade/1
```

### Response (200)

```json
[
  {
    "tipo": "recebimento",
    "endereco": null
  },
  {
    "tipo": "armazenagem",
    "endereco": "1.01.0101.A"
  },
  {
    "tipo": "separacao",
    "endereco": null
  },
  {
    "tipo": "expedicao",
    "endereco": null
  }
]
```

### Erros

**404 - Nenhuma movimentação encontrada**

```json
{
  "detail": "Nenhuma movimentação encontrada para este lote"
}
```

---

## Observações Gerais

* A API utiliza validação automática via Pydantic
* Todas as respostas seguem padrões HTTP (200, 400, 404, 422)
* O fluxo de movimentação segue regras de negócio que impedem etapas fora de ordem
* O Swagger pode ser acessado em:

http://localhost:8000/docs
