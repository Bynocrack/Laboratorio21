import asyncio, time, threading
import random as rd
from multiprocessing import Process

def descargar(url):
    print("Descargando de", url)
    time.sleep(rd.uniform(1, 5))
    print(f"OK: {url}")

async def descargar_async(url):
    print("Descargando de", url)
    await asyncio.sleep(rd.uniform(1, 5))
    print(f"OK: {url}")

urls = [f"https://api.fake.com/recurso/{i}" for i in range(3)]

def multihilo():
    inicio = time.time()

    hilos = []
    for url in urls:
        hilo = threading.Thread(target=descargar, args=(url,))
        hilos.append(hilo)
        hilo.start()
    
    for hilo in hilos:
        hilo.join()

    fin = time.time()
    return fin-inicio

def asincronia():
    async def ejecutar():
        inicio = time.time()

        await asyncio.gather(*[descargar_async(url) for url in urls])

        fin = time.time()
        return fin-inicio
    
    return asyncio.run(ejecutar())

def multiprocesamiento():
    inicio = time.time()

    procesos = []
    for url in urls:
        p = Process(target=descargar, args=(url,))
        procesos.append(p)
        p.start()
    
    for p in procesos:
        p.join()

    fin = time.time()
    return fin-inicio

if __name__ == "__main__":
    tiempos = {
        "multihilo": multihilo(),
        "asincronia": asincronia(),
        "multiprocesamiento": multiprocesamiento()
    }
    
    for metodo, duracion in tiempos.items():
        print(f"{metodo}: {duracion:.2f} segundos")
