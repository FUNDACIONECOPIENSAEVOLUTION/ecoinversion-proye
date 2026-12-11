"""Motor ECOFUND 1.0. Python 3, sin dependencias.
Uso: python motor-cost-engineering-1.0.py expediente.json
Importes en USD; conversiones e impuestos documentados en cada referencia.
No sustituye revisión técnica ni aprobación.
"""
import json, sys
from decimal import Decimal as D
from collections import defaultdict

def calcular(doc):
    flujo = [D(0) for _ in range(36)]
    faltantes, vistos = [], set()
    meses_incompletos = set()
    categorias = defaultdict(lambda: D(0))
    for p in doc["partidas"]:
        id = p["id"]
        if id in vistos:
            raise ValueError("Partida duplicada: "+id)
        vistos.add(id)
        for k in ("wbs","actividad","entregable","justificacion","unidad","responsable","elegibilidad"):
            if not p.get(k): faltantes.append(id+":"+k)
        if p["tipo"] not in ("CAPEX","OPEX"): raise ValueError(id+":tipo")
        meses = p["meses"]
        if not meses or len(set(meses)) != len(meses) or any(not isinstance(m,int) or not 1<=m<=36 for m in meses):
            raise ValueError(id+":meses")
        campos = ("cantidad","precio_usd","impuestos_usd","flete_usd","instalacion_usd","prestaciones_usd")
        ref = p.get("referencia",{})
        if any(p.get(k) is None for k in campos) or any(not ref.get(k) for k in ("proveedor","url","fecha","moneda","vigencia","confianza")):
            faltantes.append(id+":valoracion o fuente incompleta")
            meses_incompletos.update(meses)
            continue
        valores = [D(str(p[k])) for k in campos]
        if any(not v.is_finite() or v<0 for v in valores) or valores[0]==0: raise ValueError(id+":importe")
        costo = valores[0]*sum(valores[1:])
        for m in meses: flujo[m-1]+=costo
        categorias[p["tipo"]]+=costo*len(meses)
    reserva = D(0)
    for r in doc.get("riesgos",[]):
        if any(r.get(k) is None for k in ("probabilidad","impacto_usd","mes")):
            faltantes.append("riesgo:"+r["id"])
            meses_incompletos.update(range(1,37))
            continue
        prob, impacto = D(str(r["probabilidad"])), D(str(r["impacto_usd"]))
        if not 0<=prob<=1 or impacto<0 or not 1<=r["mes"]<=36: raise ValueError("riesgo:"+r["id"])
        valor=prob*impacto
        reserva+=valor; flujo[r["mes"]-1]+=valor
    if not doc.get("riesgos"): faltantes.append("registro de riesgos")
    if not vistos: faltantes.append("sin partidas")
    acumulado=[]; total=D(0)
    for v in flujo: total+=v; acumulado.append(total)
    assert total==sum(categorias.values())+reserva
    if not doc.get("riesgos") or not vistos: meses_incompletos.update(range(1,37))
    primer_incompleto = min(meses_incompletos, default=37)
    return {"id":doc["id"],"estado":"incompleto" if faltantes else "estimado pendiente de revision", "faltantes":faltantes,"subtotal_conocido_usd":str(total),"capex_usd":str(categorias["CAPEX"]),"opex_usd":str(categorias["OPEX"]),"reserva_usd":str(reserva),"meses_incompletos":sorted(meses_incompletos),"flujo_mensual_conocido_usd":list(map(str,flujo)),"curva_s_conocida_usd":list(map(str,acumulado)),"flujo_mensual_usd":[None if i in meses_incompletos else str(v) for i,v in enumerate(flujo,1)],"curva_s_usd":[None if i>=primer_incompleto else str(v) for i,v in enumerate(acumulado,1)]}
if __name__=="__main__":
    with open(sys.argv[1],encoding="utf-8") as f: print(json.dumps(calcular(json.load(f)),ensure_ascii=False,indent=2))
