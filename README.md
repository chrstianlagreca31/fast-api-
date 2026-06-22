# Progetto FastAPI - Compito

Questo progetto copre tutti gli argomenti dei manuali:
1. Introduzione FastAPI
2. Path Parameters
3. Query Parameters
4. Request Body
5. Validation

## Installazione

```bash
pip install fastapi uvicorn pydantic
```

## Avvio del server

```bash
uvicorn main:app --reload
```

## Documentazione interattiva

Apri nel browser: http://127.0.0.1:8000/docs

---

## Endpoint disponibili

### 1. Introduzione
| Metodo | URL | Descrizione |
|--------|-----|-------------|
| GET | `/` | Messaggio di benvenuto |

### 2. Path Parameters
| Metodo | URL | Descrizione |
|--------|-----|-------------|
| GET | `/items/{item_id}` | Legge un item per ID (int) |
| GET | `/users/me` | Utente corrente (percorso fisso) |
| GET | `/users/{user_id}` | Utente per ID (percorso variabile) |
| GET | `/models/{model_name}` | Modello ML con Enum (alexnet/resnet/lenet) |
| GET | `/files/{file_path:path}` | File con percorso completo |

### 3. Query Parameters
| Metodo | URL | Descrizione |
|--------|-----|-------------|
| GET | `/products/?skip=0&limit=10` | Lista prodotti con paginazione |
| GET | `/search/{item_id}?q=testo` | Ricerca con query opzionale |
| GET | `/catalog/{user_id}/items/{item_id}?q=x&short=true` | Più parametri combinati |
| GET | `/required/{item_id}?needy=valore` | Query parameter obbligatorio |

### 4. Request Body
| Metodo | URL | Body | Descrizione |
|--------|-----|------|-------------|
| POST | `/items/` | `{"name":"...", "price":9.99}` | Crea item |
| PUT | `/items/{item_id}` | `{"name":"...", "price":9.99}` | Aggiorna item |
| PATCH | `/items/{item_id}?q=x` | `{"name":"...", "price":9.99}` | Aggiornamento parziale |

### 5. Validation
| Metodo | URL | Descrizione |
|--------|-----|-------------|
| GET | `/validated-items/?q=testo` | Query validata (3-50 chars) |
| GET | `/strict-items/?q=testo` | Query obbligatoria con validazione |
| GET | `/validated-items/{item_id}` | Path validato (1 ≤ id ≤ 1000) |
| POST | `/advanced-items/` | Item con Field e validazioni avanzate |
| GET | `/filter-items/?limit=10&offset=0` | Filtro con modello Pydantic |

---

## Esempio di body per POST /items/

```json
{
  "name": "Laptop",
  "description": "Un ottimo laptop",
  "price": 999.99,
  "tax": 22.0
}
```

## Esempio di body per POST /advanced-items/

```json
{
  "name": "Telefono",
  "description": "Smartphone di ultima generazione",
  "price": 499.99,
  "tax": 10.0
}
```
