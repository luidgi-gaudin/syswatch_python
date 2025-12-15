import csv
import json
import os


def ArrondirGo(octets):
    go = (int(octets) /(1024**3)).__round__(2)
    return str(go) +" Go"

def exporter_csv(metriques, fichier):
    colonnes = [
        "timestamp",
        "hostname",
        "cpu_percent",
        "mem_total_gb",
        "mem_dispo_gb",
        "mem_percent",
        "disk_root_percent",
    ]

    fichier_existe = os.path.exists(fichier)

    with open(fichier, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=colonnes, extrasaction="ignore")

        if not fichier_existe:
            writer.writeheader()

        if isinstance(metriques, dict):
            metriques = [metriques]

        for m in metriques:
            row = {col: m.get(col, "") for col in colonnes}
            writer.writerow(row)



def _bytes_to_gb(val_bytes):
    if val_bytes in (None, ""):
        return ""
    return round(int(val_bytes) / (1024**3), 2)



def exporter_json(metriques, fichier):
    if isinstance(metriques, dict):
        nouvelles = [metriques]
    else:
        nouvelles = list(metriques)

    if os.path.exists(fichier) and os.path.getsize(fichier) > 0:
        try:
            with open(fichier, "r", encoding="utf-8") as f:
                existant = json.load(f)
            if not isinstance(existant, list):
                existant = [existant]
        except json.JSONDecodeError:
            existant = []
    else:
        existant = []

    existant.extend(nouvelles)

    with open(fichier, "w", encoding="utf-8") as f:
        json.dump(existant, f, indent=2, ensure_ascii=False)





def calculer_moyennes(fichier_csv):
    def _to_float(val):
        if val is None:
            return None
        if isinstance(val, (int, float)):
            return float(val)
        s = str(val).strip()
        if s == "":
            return None
        try:
            return float(s)
        except ValueError:
            return None

    cpu_vals = []
    mem_vals = []

    with open(fichier_csv, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            cpu = _to_float(row.get("cpu_percent"))
            mem = _to_float(row.get("mem_percent"))

            if cpu is not None:
                cpu_vals.append(cpu)
            if mem is not None:
                mem_vals.append(mem)

    def _stats(values):
        if not values:
            return {"moy": None, "min": None, "max": None}
        return {
            "moy": sum(values) / len(values),
            "min": min(values),
            "max": max(values),
        }

    return {
        "cpu": _stats(cpu_vals),
        "memoire": _stats(mem_vals),
        "lignes_utilisees": max(len(cpu_vals), len(mem_vals)),
    }

def afficher_moyenne(moyennes):
    cpu = moyennes["cpu"]
    memoire = moyennes["memoire"]
    print("===== CPU =====")
    print(f"moyenne cpu : {float(cpu["moy"]).__round__(2)} %")
    print(f"minimum cpu : {float(cpu["min"]).__round__(2)} %")
    print(f"maximum cpu : {float(cpu["max"]).__round__(2)} %")
    print("===== Ram =====")
    print(f"moyenne ram : {float(memoire["moy"]).__round__(2)} %")
    print(f"minimum ram : {float(memoire["min"]).__round__(2)} %")
    print(f"maximum ram : {float(memoire["max"]).__round__(2)} %")
    print(f"{int(moyennes["lignes_utilisees"])} Lignes utilisée pour le calcule")

def detecter_pics(fichier_csv, seuil_cpu, seuil_mem):
    def _to_float(val):
        if val is None:
            return None
        if isinstance(val, (int, float)):
            return float(val)
        s = str(val).strip()
        if s == "":
            return None
        try:
            return float(s)
        except ValueError:
            return None

    lignes = []
    with open(fichier_csv, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            cpu = _to_float(row.get("cpu_percent"))
            mem = _to_float(row.get("mem_percent"))
            timestamp = row.get("timestamp")

            if (cpu > seuil_cpu) | (mem > seuil_mem):
                lignes.append({"timestamp": timestamp,"cpu": cpu, "mem": mem})


    return lignes

def Afficher_Pics(pics):
    print("===== Pics usage =====")
    if not pics:
        print("aucun pics")
        return
    for i in pics:
        print(f"Cpu : {i.get('cpu')}%        memoire: {i.get('mem')}%         heure : {i.get('timestamp')}")
