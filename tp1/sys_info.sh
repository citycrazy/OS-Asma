#!/bin/bash

# ==================================================
#  sys_info.sh - System Information Script
#  Displays OS, user, and working directory details
# ==================================================

echo "=================================================="
echo "         SYSTEM INFORMATION REPORT"
echo "=================================================="

# 1. OS Name and Kernel Version
# uname -r retrieves the kernel release string
# uname -m retrieves the hardware architecture
echo -e "\033[1;32m[+] Operating System & Kernel Version:\033[0m"
KERNEL=$(uname -r)
ARCH=$(uname -m)
if [ -f /etc/os-release ]; then
    # /etc/os-release contains standardised key=value distro metadata
    . /etc/os-release
    echo "    Distribution : $PRETTY_NAME"
else
    echo "    OS           : $(uname -s)"
fi
echo "    Kernel       : $KERNEL"
echo "    Architecture : $ARCH"

echo "--------------------------------------------------"

# 2. Current Logged-in User
# id -un returns the effective username; id -u returns numeric UID
echo -e "\033[1;34m[+] Current User Information:\033[0m"
echo "    Username  : $(id -un)"
echo "    User ID   : $(id -u)"
echo "    Group     : $(id -gn)"

echo "--------------------------------------------------"

# 3. Current Working Directory and Hostname
# $PWD is set by the shell; hostname returns the machine name
echo -e "\033[1;35m[+] Current Working Directory:\033[0m"
echo "    Path      : $PWD"
echo "    Hostname  : $(hostname)"

echo "=================================================="
