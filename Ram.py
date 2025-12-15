import psutil
from Helpers import ArrondirGo

def GetTotalRam():
    ram = psutil.virtual_memory()
    return ram.total

def GetAvailibleRam():
    availableRam = psutil.virtual_memory()
    return availableRam.free

def GetUsedRam():
    UsedRam = psutil.virtual_memory()
    return UsedRam.used

def GetRamPercentage():
    ramPercent = psutil.virtual_memory()
    return ramPercent.percent

def collecter_memoire():
    d = {"total": GetTotalRam(), "disponible": GetAvailibleRam(), "pourcentage": GetRamPercentage()}
    return d

def AfficherRam(data_ram):
    print("====== Mémoire Vive ======")
    print("Total : " + ArrondirGo(data_ram["total"]))
    print("Disponible : "+ ArrondirGo(data_ram["disponible"]))
    print("Pourcentage : "+ str(data_ram["pourcentage"]) +"%")