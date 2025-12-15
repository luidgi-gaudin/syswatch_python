import platform

def GetOs():
    return platform.system()

def GetOsVersion():
    return platform.version()

def GetPlateformArchitecture():
    return platform.architecture()

def GetMachineName():
    return platform.node()

def GetPythonVersion():
    return platform.python_version()

def collecter_info_systeme():
    d = {"os": GetOs(), "version": GetOsVersion(), "architecture": GetPlateformArchitecture(), "hostname": GetMachineName() }
    return d

def AfficherOs(data_OS):
    print("======== OS ========")
    print("système d'exploitation: "+ data_OS["os"])
    print("Version Système : "+ data_OS["version"])
    print("Architecture : "+ str(data_OS["architecture"][0]))
    print("Nom de la machine : "+ data_OS["hostname"])
    print("Version Python : "+ GetPythonVersion())
