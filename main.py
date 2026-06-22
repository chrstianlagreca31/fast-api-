from fastapi import FastAPI, Query, Path
from pydantic import BaseModel, Field
from typing import Annotated
from enum import Enum


app = FastAPI(
    title="Progetto FastAPI",
    description="API completa che dimostra: introduzione, path parameters, query parameters, request body e validazione.",
    version="1.0.0"
)

@app.get("/")
async def root():
    return {"message": "Ciao Mondo! Benvenuto nella mia API FastAPI 🚀"}




# 2.1 Path parameter base
@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return {"item_id": item_id}

# 2.2 Ordine corretto: percorso fisso prima di quello variabile
@app.get("/users/me")
async def read_user_me():
    return {"user_id": "utente corrente"}

@app.get("/users/{user_id}")
async def read_user(user_id: str):
    return {"user_id": user_id}

# 2.3 Path parameter con Enum (valori predefiniti)
class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"

@app.get("/models/{model_name}")
async def get_model(model_name: ModelName):
    if model_name is ModelName.alexnet:
        return {"model_name": model_name, "message": "Deep Learning FTW!"}
    if model_name.value == "lenet":
        return {"model_name": model_name, "message": "LeCNN all the images"}
    return {"model_name": model_name, "message": "Have some residuals"}

# 2.4 Path parameter che contiene un percorso
@app.get("/files/{file_path:path}")
async def read_file(file_path: str):
    return {"file_path": file_path}




fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]


@app.get("/products/")
async def read_products(skip: int = 0, limit: int = 10):
    return fake_items_db[skip: skip + limit]

# 3.2 Query parameter opzionale
@app.get("/search/{item_id}")
async def search_item(item_id: str, q: str | None = None):
    if q:
        return {"item_id": item_id, "q": q}
    return {"item_id": item_id}


@app.get("/catalog/{user_id}/items/{item_id}")
async def read_user_item(
    user_id: int,
    item_id: str,
    q: str | None = None,
    short: bool = False
):
    item = {"item_id": item_id, "owner_id": user_id}
    if q:
        item.update({"q": q})
    if not short:
        item.update({"description": "Questo è un elemento con una descrizione lunga."})
    return item


@app.get("/required/{item_id}")
async def read_required_item(item_id: str, needy: str):
    return {"item_id": item_id, "needy": needy}




class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None

# 4.1 POST con request body
@app.post("/items/")
async def create_item(item: Item):
    item_dict = item.model_dump()
    if item.tax:
        price_with_tax = item.price + item.tax
        item_dict.update({"price_with_tax": price_with_tax})
    return item_dict


@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item):
    return {"item_id": item_id, **item.model_dump()}


@app.patch("/items/{item_id}")
async def partial_update_item(item_id: int, item: Item, q: str | None = None):
    result = {"item_id": item_id, **item.model_dump()}
    if q:
        result.update({"q": q})
    return result





@app.get("/validated-items/")
async def read_validated_items(
    q: Annotated[str | None, Query(min_length=3, max_length=50)] = None
):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results


@app.get("/strict-items/")
async def read_strict_items(
    q: Annotated[str, Query(min_length=3, max_length=50)] = ...
):
    return {"items": [{"item_id": "Foo"}], "q": q}


@app.get("/validated-items/{item_id}")
async def read_validated_item(
    item_id: Annotated[int, Path(title="ID dell'elemento", ge=1, le=1000)],
    q: Annotated[str | None, Query(max_length=50)] = None
):
    result = {"item_id": item_id}
    if q:
        result.update({"q": q})
    return result


class ItemAdvanced(BaseModel):
    name: str
    description: str | None = Field(None, title="Descrizione dell'elemento", max_length=300)
    price: float = Field(..., gt=0, description="Il prezzo deve essere maggiore di zero")
    tax: float | None = None

@app.post("/advanced-items/")
async def create_advanced_item(item: ItemAdvanced):
    item_dict = item.model_dump()
    if item.tax:
        item_dict.update({"price_with_tax": item.price + item.tax})
    return item_dict


class FilterParams(BaseModel):
    model_config = {"extra": "forbid"}
    limit: int = Field(100, gt=0, le=100)
    offset: int = Field(0, ge=0)
    order_by: str = "created_at"
    tags: list[str] = []

@app.get("/filter-items/")
async def filter_items(filter_query: Annotated[FilterParams, Query()]):
    return filter_query
