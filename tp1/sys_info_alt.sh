#!/bin/bash

# ==================================================
#  sys_info_alt.sh - Alternative System Info Script
#  Uses helper functions and printf for all output
# ==================================================

# Helper functions — each collects one piece of info
get_os_name() {
    if [ -f /etc/os-release ]; then
        grep '^NAME=' /etc/os-release | cut -d'=' -f2 | tr -d '"'
    else
        uname -s
    fi
}

get_kernel() { uname -r; }
get_arch()   { uname -m; }
get_user()   { id -un; }
get_uid()    { id -u; }
get_dir()    { pwd; }
get_host()   { hostname; }

# ---- Display ----
printf "\033[1;36m========================================\033[0m\n"
printf "\033[1;36m   SYSTEM INFORMATION (ALT VERSION)\033[0m\n"
printf "\033[1;36m========================================\033[0m\n"

printf "\033[1;32m[+] Système d'exploitation :\033[0m\n"
printf "    Nom          : %s\n" "$(get_os_name)"
printf "    Noyau        : %s\n" "$(get_kernel)"
printf "    Architecture : %s\n" "$(get_arch)"
printf -- "----------------------------------------\n"

printf "\033[1;34m[+] Utilisateur courant :\033[0m\n"
printf "    Login        : %s\n" "$(get_user)"
printf "    UID          : %s\n" "$(get_uid)"
printf -- "----------------------------------------\n"

printf "\033[1;35m[+] Environnement de travail :\033[0m\n"
printf "    Répertoire   : %s\n" "$(get_dir)"
printf "    Hôte machine : %s\n" "$(get_host)"
printf "\033[1;36m========================================\033[0m\n"
