import random
import time

def gerar_dados():
        return {
            "sensor": "Sensor01",
            "temperatura": round(random.uniform(20, 30), 2),
            "umidade": round(random.uniform(40, 80), 2),
            "pressao": round(random.uniform(1010, 1020), 2),
            "unidade_temp": "C",
            "unidade_umidade": "%",
            "unidade_pressao": "hPa",
            "timestamp": time.time()
        }
        