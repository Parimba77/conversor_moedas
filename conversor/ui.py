import sys
from .api import get_symbols, convert

def run():
    print("Conversor de moedas (terminal) — baseado em exchangerate.host")
    symbols = get_symbols()
    if not symbols:
        print("Não foi possível carregar códigos de moedas. O programa seguirá sem validação.")

    while True:
        user = input("\nQuantidade (ou 'sair' para encerrar, 'lista' para ver códigos): ").strip()
        if user.lower() in ("sair", "quit", "q"):
            print("Até mais!")
            sys.exit(0)
        if user.lower() == "lista":
            if symbols:
                codes = sorted(symbols.items())
                print("\nAlguns códigos disponíveis:")
                for code, info in codes[:40]:
                    desc = info.get("description") if isinstance(info, dict) else str(info)
                    print(f"{code} — {desc}")
            else:
                print("Lista de códigos não disponível.")
            continue
        try:
            amount = float(user.replace(",", "."))
        except ValueError:
            print("Quantidade inválida. Tente novamente (ex: 10 ou 12.34).")
            continue
        frm = input("De (código, ex: USD): ").strip().upper()
        to = input("Para (código, ex: BRL): ").strip().upper()
        if symbols:
            if frm not in symbols:
                print(f"Código '{frm}' não encontrado. Use 'lista' para ver opções.")
                continue
            if to not in symbols:
                print(f"Código '{to}' não encontrado. Use 'lista' para ver opções.")
                continue
        try:
            result, rate = convert(amount, frm, to)
            if rate:
                print(f"\n{amount:.2f} {frm} = {result:.2f} {to}  (taxa: 1 {frm} = {rate:.6f} {to})")
            else:
                print(f"\n{amount:.2f} {frm} = {result:.2f} {to}")
        except Exception as e:
            print("Erro ao converter:", e)
