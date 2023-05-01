import numpy as np
def calculate_generate_po(sku, demand_forecast, current_inv, lead_time, moq, unit_price, supplier):
    safety = demand_forecast * 0.3 * (lead_time**0.5)
    need = max(0, demand_forecast * lead_time + safety - current_inv)
    qty = max(moq, int((need // moq + 1) * moq)) if need > 0 else 0
    total = qty * unit_price
    return {"sku": sku, "supplier": supplier, "qty": qty, "unit_price": unit_price, "total": round(total, 2), "safety_stock": round(safety, 0), "action": "order" if qty > 0 else "no_action"}
if __name__=="__main__":
    print(calculate_generate_po("SKU-001", 200, 150, 7, 100, 12.50, "Acme Corp"))
