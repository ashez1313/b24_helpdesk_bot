#!/bin/bash

set -e

# --- colors ---
GREEN="\033[0;32m"
YELLOW="\033[1;33m"
BLUE="\033[0;34m"
RED="\033[0;31m"
NC="\033[0m"

# --- helpers ---
print_header() {
  echo -e "${BLUE}"
  echo "=============================="
  echo "  🤖 B24 Ticket Bot Manager"
  echo "=============================="
  echo -e "${NC}"
}

print_success() {
  echo -e "${GREEN}$1${NC}"
}

print_warn() {
  echo -e "${YELLOW}$1${NC}"
}

print_error() {
  echo -e "${RED}$1${NC}"
}

# --- commands ---
cmd_up() {
  if [ "$1" == "-d" ]; then
    print_success "[CMD] Starting in background..."
    docker compose up -d --build
  else
    print_success "[CMD] Starting in foreground..."
    docker compose up --build
  fi
}

cmd_down() {
  print_warn "[CMD] Stopping services..."
  docker compose down
}

cmd_restart() {
  print_warn "[CMD] Restarting bot..."
  docker compose restart bot
}

cmd_logs() {
  docker compose logs -f bot
}

cmd_logs_all() {
  docker compose logs -f
}

cmd_build() {
  print_warn "[CMD] Building containers..."
  docker compose build
}

cmd_exec() {
  print_warn "[CMD] Entering bot container..."
  docker compose exec bot bash
}

cmd_status() {
  docker compose ps
}

# --- interactive menu ---
show_menu() {
  print_header
  echo "1) 🚀 ▶️   Start (foreground)"
  echo "2) 🚀 💤   Start (background)"
  echo "3) 🛑 ⏹️   Stop"
  echo "4) 🔄 ♻️   Restart bot"
  echo "5) 📜 🔍   Logs (bot) (Press CTRL+C to exit)"
  echo "6) 📜 📦   Logs (all) (Press CTRL+C to exit)"
  echo "7) 🏗️ 🔧   Build"
  echo "8) 🐚 📦   Exec into container"
  echo "9) 📊 📡   Status"
  echo "0) ❌ 🚪   Exit"
  echo ""
  read -p "👉 Select option: " choice

  case $choice in
    1) cmd_up ;;
    2) cmd_up -d ;;
    3) cmd_down ;;
    4) cmd_restart ;;
    5) cmd_logs ;;
    6) cmd_logs_all ;;
    7) cmd_build ;;
    8) cmd_exec ;;
    9) cmd_status ;;
    0) exit 0 ;;
    *) print_error "❗ Invalid option" ;;
  esac
}
# --- main ---
COMMAND=$1

if [ -z "$COMMAND" ]; then
  while true; do
    show_menu
    echo ""
    read -p "Press Enter to continue..."
  done
else
  case "$COMMAND" in
    up) cmd_up $2 ;;
    down) cmd_down ;;
    restart) cmd_restart ;;
    logs) cmd_logs ;;
    logs-all) cmd_logs_all ;;
    build) cmd_build ;;
    exec) cmd_exec ;;
    status) cmd_status ;;
    *)
      print_error "Unknown command"
      echo "Usage: $0 {up [-d]|down|restart|logs|logs-all|build|exec|status}"
      exit 1
      ;;
  esac
fi