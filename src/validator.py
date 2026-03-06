def validate_vm_config(name, ram_gb,cpu_cores):
    """
   Checks if the VM settings are correct.
Returns True if everything is correct, otherwise returns False.
    """
    # 1. name check
    if not name or len(name) < 3:
        print("has to be at least 3 characters long.")
        return False
    
    # 2. RAM check (must be a positive integer)
    if not isinstance(ram_gb, int) or ram_gb <= 0:
        print("❌ Error: RAM amount must be a positive integer.")
        return False
    if not isinstance(cpu_cores, int) or cpu_cores <= 0:
        print("❌ Error: CPU cores must be a positive integer.")
        return False

    print(f"✅ The VM named '{name}' with {ram_gb}GB RAM passed validation!")
    return True

# test cases
if __name__ == "__main__":
    validate_vm_config("Web-Server", 8, 2)    # valid
    validate_vm_config("DB", 4, 4)            # invalid - name too short
    validate_vm_config("App-Server", 16, 64)  # invalid - too many CPU cores