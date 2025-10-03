import requests

BASE_URL = "https://api.exchangerate.host"

def get_symbols():
    try:
        resp = requests.get(f"{BASE_URL}/symbols", timeout=10)
        resp.raise_for_status()
        data = resp.json()
        return data.get("symbols", {})
    except Exception as e:
        print("Aviso: não foi possível obter lista de moedas:", e)
        return {}

def convert(amount, frm, to):
    params = {"from": frm.upper(), "to": to.upper(), "amount": amount}
    resp = requests.get(f"{BASE_URL}/convert", params=params, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    if "result" in data and data["result"] is not None:
        rate = data.get("info", {}).get("rate")
        return data["result"], rate
    raise ValueError("Resposta inválida da API")
