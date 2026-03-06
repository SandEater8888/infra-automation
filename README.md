# Infrastructure Automation Tool

A professional DevOps tool for managing cloud infrastructure and server configurations. This project automates the process of validating inputs, managing machine metadata, and provisioning AWS infrastructure using Terraform.

## Project Structure
```text
├── src/                # Core Python logic (Validation & Management)
├── scripts/            # Automation and environment setup scripts
├── terraform/          # Infrastructure as Code (AWS Provisioning)
├── configs/            # Configuration files and instance metadata
└── README.md           # Project documentation
 Features
Instance Validation: Ensures all JSON configurations meet security and naming standards.

Machine Management: Centralized control for handling instance metadata.

Automated Provisioning: One-click infrastructure deployment using Terraform and AWS.

Advanced Logging: Detailed logs for every operation, stored in the logs/ directory.

🛠 Prerequisites
Python 3.x

Terraform (installed and added to PATH)

AWS CLI (configured with valid credentials)

How to Use
1. Setup Environment
Clone the repository and install dependencies (if any):

Bash
git clone [https://github.com/SandEater8888/infra-automation.git](https://github.com/SandEater8888/infra-automation.git)
cd infra-automation
2. Infrastructure Setup (Terraform)
Initialize and apply the Terraform configuration:

Bash
cd terraform
terraform init
terraform apply
3. Run the Automation Tool
Execute the main logic from the root directory:

Bash
python src/main.py
Configuration
Instance details are managed via JSON files located in the configs/ directory. Modify instances.json to add or update server definitions.

Created by Tomer - DevOps & Infrastructure Automation