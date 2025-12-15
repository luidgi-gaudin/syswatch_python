import time
from datetime import datetime
from Cpu import AfficherCPU, collecter_info_cpu
from Disk import AfficherDisk, collecter_disques
from Helpers import exporter_csv, _bytes_to_gb, exporter_json, calculer_moyennes, afficher_moyenne, Afficher_Pics, \
    detecter_pics
from Os import AfficherOs, collecter_info_systeme
from Ram import AfficherRam, collecter_memoire


def collecter_tous():

    d = {"cpu": collecter_info_cpu(),
         "memoire": collecter_memoire(),
         "systeme": collecter_info_systeme(),
         "disque": collecter_disques(),
         "timestamp": str(datetime.now().time())
    }

    return d

def getMetric(metric_datas):
    cpu = metric_datas.get("cpu", {}) or {}
    mem = metric_datas.get("memoire", {}) or {}
    sysinfo = metric_datas.get("systeme", {}) or {}
    disks = metric_datas.get("disque", {}) or {}

    root_percent = ""
    candidates = ("C:\\", "/")
    for _, part in disks.items():
        mp = (part or {}).get("point_montage")
        if mp in candidates:
            root_percent = (part or {}).get("pourcentage", "")
            break
    if root_percent == "" and disks:
        first_part = next(iter(disks.values()))
        root_percent = (first_part or {}).get("pourcentage", "")

    return {
        "timestamp": metric_datas.get("timestamp", ""),
        "hostname": sysinfo.get("hostname", ""),
        "cpu_percent": cpu.get("utilisation", ""),
        "mem_total_gb": _bytes_to_gb(mem.get("total")),
        "mem_dispo_gb": _bytes_to_gb(mem.get("disponible")),
        "mem_percent": mem.get("pourcentage", ""),
        "disk_root_percent": root_percent,
    }

def collecter_en_continue(intervalle, nombre):
    if nombre == 0:
        nombre = -1

    try:
        while nombre != 0:
            nombre -= 1
            all_data = collecter_tous()
            AfficherOs(all_data["systeme"])
            AfficherCPU(all_data["cpu"])
            AfficherRam(all_data["memoire"])
            AfficherDisk(all_data["disque"])

            metrique = getMetric(all_data)
            exporter_csv(metrique, "metriques.csv")

            time.sleep(intervalle)
    except KeyboardInterrupt:
        print("Arret Manuel ctrl + C a été pressé.")


if __name__ == "__main__":
   collecter_en_continue(2, 0)
   afficher_moyenne(calculer_moyennes("metriques.csv"))
   Afficher_Pics(detecter_pics("metriques.csv", 25.4, 65))
   print("processus terminé")
