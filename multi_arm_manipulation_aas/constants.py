class Robot:
    def __init__(self, namespace, type, ip):
        self.namespace = namespace
        self.type = type
        self.ip = ip

R1 = Robot(namespace = "/r1",
           type      = "ur7e",
           ip        = "192.168.0.1")

R2 = Robot(namespace = "/r2",
           type      = "ur5",
           ip        = "192.168.0.2")

IP_HOST = "192.168.0.100"
DASHBOARD_PORT = "29999"
PACKAGE_NAME = 'multi_arm_manipulation_aas'
