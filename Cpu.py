import psutil
import platform

def GetCpuReference():
    CpuReference = platform.processor()
    return CpuReference

def GetCpuUsagePerCore():
    usagePerCore = psutil.cpu_percent(interval=1, percpu=True)
    return usagePerCore
def GetCpuUsage():
    usageTotal = psutil.cpu_percent(interval=1)
    return usageTotal

def GetNumberCpuCores():
    return psutil.cpu_count(logical=False)

def GetCpuLogicalCores():
    LogicalCores = psutil.cpu_count(logical=True) - GetNumberCpuCores()
    return LogicalCores
def GetCpuFrequency():
    Frequency = psutil.cpu_freq(percpu=False)
    ActualFrequent = Frequency.current
    return ActualFrequent

def GetCpuCoresFrequency():
    FrequencyPerCore = psutil.cpu_freq(percpu=True)
    return FrequencyPerCore

def GetAvgCpuUsage():
    AvgCpuUsage = psutil.getloadavg()
    return AvgCpuUsage

def collecter_info_cpu():
    d = {"coeur_physique": GetNumberCpuCores(), "coeur_logique": GetCpuLogicalCores(), "utilisation": GetCpuUsage()}
    return d

def AfficherCPU(data_cpu):
    isThread = False
    print("========== CPU ==========")
    print("Fréquence : " + str(GetCpuFrequency() / 1000) + "Ghz")
    print("Utilisation : " + str(data_cpu["utilisation"]) + "%")
    print("Coeur physique : " + str(data_cpu["coeur_physique"]))
    print("Coeur logique : " + str(data_cpu["coeur_logique"]))
    print("====== Utilisation par coeur ======")
    #for i in range(data_cpu["coeur_physique"]+data_cpu["coeur_logique"]):
    #   if i+1 > data_cpu["coeur_physique"]:
    #       isThread = True
    #   print("Coeur "+ str(i+1) + ("(Logique)" if isThread else "") +" : " + str(GetCpuUsagePerCore()[i]) + "%")
