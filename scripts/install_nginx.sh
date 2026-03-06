#!/bin/bash

# Define the log file path (navigating from scripts/ to logs/)
LOG_FILE="../logs/provisioning.log"

log() {
    local message="[$(date +'%Y-%m-%d %H:%M:%S')] [BASH] $1"
    echo "$message"
    echo "$message" >> "$LOG_FILE"
}

log "INFO: Starting Nginx installation service..."

# Check if Nginx is installed
if command -v nginx > /dev/null 2>&1; then
    log "INFO: Nginx already exists. No action needed."
else
    log "WARN: Nginx not found. Attempting installation..."
    # Simulating installation for the log
    log "ERROR: Cannot install Nginx - apt-get not found (Environment: Non-Linux)"
    exit 1
fi

log "SUCCESS: Bash script finished execution."