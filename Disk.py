import psutil
from psutil import disk_partitions
from Helpers import ArrondirGo


def GetDiskUsage(mountPoint):
    try:
        DiskUsage = psutil.disk_usage(mountPoint)
    except:
        DiskUsage = None
        print(f"erreur dans le récupération des utilisation de la partition {mountPoint}")
    return DiskUsage



def GetDiskPartitions():
    try:
        diskParts = psutil.disk_partitions()
    except:
        diskParts = None
        print("aucune partition trouvée")
    return diskParts

def collecter_disques():
    diskParts = GetDiskPartitions()
    d = {}

    for i, part in enumerate(diskParts, start=1):
        diskUsage = GetDiskUsage(part.mountpoint)
        d[f"{i}"] = {
            "point_montage": part.mountpoint,
            "total": diskUsage.total,
            "utilise": diskUsage.used,
            "pourcentage": diskUsage.percent
        }
    return d

def AfficherDisk(disk_data):
    print("===== Disque dur =====")
    for i, diskPartActual in disk_data.items():
        print("Lecteur : " + diskPartActual["point_montage"] )
        print("Totale : " + ArrondirGo(diskPartActual["total"]))
        print("Utilisé : " + ArrondirGo(diskPartActual["utilise"]))
        print("Utilisation : " + str(diskPartActual["pourcentage"]) + "%")
        print("===================")