from models import VMConfig
from machine import Machine  
from storage import save_vm_config, generate_terraform_vars
from logger import logger
import subprocess
import os

def run_provisioning(vm_name):
    """Executes the legacy .bat script for provisioning"""
    logger.info(f"Initiating script for: {vm_name}")
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    script_path = os.path.join(current_dir, '..', 'scripts', 'install_service.bat')

    try:
        command = f'"{script_path}" {vm_name}'
        result = subprocess.run(command, capture_output=True, text=True, shell=True)
        
        if result.returncode == 0:
            logger.info("Script output:\n" + result.stdout.strip())
        else:
            logger.error(f"Script failed: {result.stderr.strip()}")
    except Exception as e:
        logger.error(f"Error in run_provisioning: {e}")

def run_tool():
    """Main logic refactored to use the Machine class"""
    logger.info("--- Infrastructure Provisioning Tool Started ---")
    
    try:
        # 1. User Input
        name = input("Enter VM Name: ")
        ram = int(input("Enter RAM (GB): "))
        cpu = int(input("Enter CPU Cores: "))
        os_type = input("Enter OS (default: Ubuntu 22.04): ") or "Ubuntu 22.04"

        # 2. Validation using Pydantic 
        vm_validation = VMConfig(name=name, ram=ram, cpu=cpu, os=os_type)
        
        # 3. Refactor: Create an instance of the Machine class
        my_machine = Machine(
            name=vm_validation.name, 
            ram=vm_validation.ram, 
            cpu=vm_validation.cpu, 
            os_type=vm_validation.os
        )

        # 4. Use the class method to get dictionary representation
        config_dict = my_machine.to_dict()

        # 5. Save to JSON and Generate Terraform vars
        save_vm_config(config_dict)
        generate_terraform_vars(config_dict)

        # 6. Execute scripts using the machine name from the object
        logger.info(f"Initiating provisioning for: {my_machine.name}")
        run_provisioning(my_machine.name)

        # 7. Execute Service Installation (The NEW Bash script)
        install_service_bash(my_machine.name)
        
        # Example of calling the provisioning function
        run_provisioning(my_machine.name)

    except ValueError as e:
        logger.error(f"Invalid input type: {e}")
    except Exception as e:
        logger.error(f"An unexpected error occurred: {e}")

    logger.info("--- Tool Finished ---")

def install_service_bash(vm_name):
    """Executes the Bash script to install Nginx"""
    logger.info(f"Connecting to {vm_name} to install Nginx via Bash...")
    
    script_path = "./scripts/install_nginx.sh"

    try:
        result = subprocess.run(
            ['bash', script_path], 
            capture_output=True, 
            text=True,
            shell=True 
        )
        
        if result.returncode == 0:
            logger.info(f"Bash Script Output:\n{result.stdout.strip()}")
        else:
            logger.error(f"Bash Script failed with code {result.returncode}")
            logger.error(f"Error: {result.stderr.strip()}")
            
    except Exception as e:
        logger.error(f"Bash execution failed: {e}")

        
if __name__ == "__main__":
    run_tool()