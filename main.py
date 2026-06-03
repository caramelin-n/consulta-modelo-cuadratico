from fastapi import FastAPI
import redis
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

cache = redis.Redis(host="IP_DE_TU_VM_CACHE", port=6379, db=0, decode_responses=True)


app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
)


@app.get("/calcular")
def calcular_ecuacion(x: int):

    resultado_cache = cache.get(str(x))
    if resultado_cache:
        return {"fuente": "Caché Redis", "x": x, "y": resultado_cache}

    y = 2 * (x**2) + 5 * x + 3

    cache.set(str(x), str(y))

    return {"fuente": "Cálculo nuevo del Backend", "x": x, "y": y}
