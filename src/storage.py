import json
import os
from logger import logger

# Get absolute paths to ensure reliability across different environments
current_file_path = os.path.abspath(__file__)
src_folder = os.path.dirname(current_file_path)
project_root = os.path.dirname(src_folder)

# Define paths for configuration storage
CONFIG_DIR = os.path.join(project_root, "configs")
CONFIG_PATH = os.path.join(CONFIG_DIR, "instances.json")

def save_vm_config(vm_data: dict):
    """
    Saves the validated VM data into a central JSON tracking file.
    """
    # Create configs directory if it doesn't exist
    if not os.path.exists(CONFIG_DIR):
        os.makedirs(CONFIG_DIR)
        logger.info(f"Created directory: {CONFIG_DIR}")
    
    instances = []
    # Load existing instances if the file exists
    if os.path.exists(CONFIG_PATH):
        with open(CONFIG_PATH, 'r', encoding='utf-8') as f:
            try:
                instances = json.load(f)
            except json.JSONDecodeError:
                instances = []

    # Add the new VM configuration
    instances.append(vm_data)
    
    # Save back to the JSON file
    with open(CONFIG_PATH, 'w', encoding='utf-8') as f:
        json.dump(instances, f, indent=4)
    
    logger.info(f"Configuration saved at: {os.path.abspath(CONFIG_PATH)}")

def generate_terraform_vars(vm_data: dict):
    """
    Generates a terraform.tfvars file from the VM configuration data.
    Terraform uses this file to automatically populate defined variables.
    """
    # Calculate the path to the terraform directory
    terraform_dir = os.path.join(project_root, "terraform")
    tfvars_path = os.path.join(terraform_dir, "terraform.tfvars")
    
    # Ensure the terraform directory exists before writing
    if not os.path.exists(terraform_dir):
        os.makedirs(terraform_dir)

    # Write the data in HCL (HashiCorp Configuration Language) format
    with open(tfvars_path, 'w', encoding='utf-8') as f:
        f.write(f'instance_name = "{vm_data["name"]}"\n')
        f.write(f'cpu_cores     = {vm_data["cpu"]}\n')
        f.write(f'ram_gb        = {vm_data["ram"]}\n')
    
    logger.info(f"Terraform variables generated at: {tfvars_path}")