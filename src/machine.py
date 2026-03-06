from logger import logger

class Machine:
    def __init__(self, name, ram, cpu, os_type="Ubuntu 22.04"):
        self.name = name
        self.ram = ram
        self.cpu = cpu
        self.os_type = os_type
        
        # Log machine creation immediately upon instantiation
        logger.info(f"Machine object created: {self.name} ({self.cpu} Cores, {self.ram}GB RAM)")

    def to_dict(self):
        """Returns a dictionary representation of the machine details"""
        return {
            "name": self.name,
            "ram": self.ram,
            "cpu": self.cpu,
            "os": self.os_type
        }

    def __str__(self):
        return f"Machine(Name: {self.name}, OS: {self.os_type})"