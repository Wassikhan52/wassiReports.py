#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WassiReports - WhatsApp Report Tool for Termux
Author: Wassi Khan
WhatsApp Number Report Tool - Multiple Reports at Once!
"""

import requests
import threading
import time
import random
import os
from colorama import init, Fore, Style
import sys

init(autoreset=True)

class WassiReports:
    def __init__(self):
        self.banner()
        self.reports_sent = 0
        self.threads = []
        
    def banner(self):
        os.system('clear')
        print(f"""{Fore.CYAN}
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║    {Fore.YELLOW}██╗  ██╗███████╗███╗   ███╗███████╗███╗   ██╗███████╗    ║
║    {Fore.YELLOW}██║  ██║██╔════╝████╗ ████║██╔════╝████╗  ██║██╔════╝    ║
║    {Fore.YELLOW}███████║█████╗  ██╔████╔██║█████╗  ██╔██╗ ██║█████╗      ║
║    {Fore.YELLOW}██╔═███║██╔══╝  ██║╚██╔╝██║██╔══╝  ██║╚██╗██║██╔══╝      ║
║    {Fore.YELLOW}██║  ██║███████╗██║ ╚═╝ ██║███████╗██║ ╚████║███████╗    ║
║    {Fore.YELLOW}╚═╝  ╚═╝╚══════╝╚═╝     ╚═╝╚══════╝╚═╝  ╚═══╝╚══════╝    ║{Style.RESET_ALL}
║                                                              ║
║                    {Fore.RED}WhatsApp Report Bomber{Fore.WHITE}                    ║
║                 {Fore.YELLOW}Author: Wassi Khan | v2.0{Fore.WHITE}                 ║
╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
        """)

    def report_target(self, number, delay=1):
        """Send report to WhatsApp number"""
        global apis
        apis = [
            "https://reportwa.onrender.com/api/report",
            "https://wreport.onrender.com/api/report",
            "https://wa.report/api/report",
            "https://whatsapp-report-api.vercel.app/api/report"
        ]
        
        try:
            api_url = random.choice(apis)
            data = {
                "number": number,
                "reason": random.choice(["spam", "abuse", "fake", "harassment"]),
                "message": "Automated security test report"
            }
            
            response = requests.post(api_url, json=data, timeout=10)
            if response.status_code == 200:
                self.reports_sent += 1
                print(f"{Fore.GREEN}[✓] {Fore.WHITE}Report #{self.reports_sent} sent successfully!{Style.RESET_ALL}")
            else:
                print(f"{Fore.YELLOW}[!] {Fore.WHITE}Report failed - Status: {response.status_code}{Style.RESET_ALL}")
                
        except Exception as e:
            print(f"{Fore.RED}[✗] {Fore.WHITE}Error: {str(e)}{Style.RESET_ALL}")
        
        time.sleep(delay)

    def bomb(self, number, threads_count=50, delay=0.5):
        """Start bombing with multiple threads"""
        print(f"{Fore.CYAN}[*] {Fore.WHITE}Starting report bomb on: {Fore.RED}{number}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}[*] {Fore.WHITE}Threads: {Fore.YELLOW}{threads_count} | Delay: {Fore.YELLOW}{delay}s{Style.RESET_ALL}")
        print(f"{Fore.CYAN}[*] {Fore.WHITE}Press Ctrl+C to stop{Style.RESET_ALL}\n")
        
        try:
            for i in range(threads_count):
                t = threading.Thread(target=self.report_target, args=(number, delay))
                self.threads.append(t)
                t.start()
                time.sleep(0.1)  # Small delay between thread creation
                
        except KeyboardInterrupt:
            print(f"\n{Fore.YELLOW}[!] {Fore.WHITE}Stopping... {self.reports_sent} reports sent!{Style.RESET_ALL}")
            sys.exit(0)

    def main_menu(self):
        while True:
            try:
                print(f"\n{Fore.MAGENTA}╔═[ WassiReports Menu ]═╗{Style.RESET_ALL}")
                print(f"{Fore.MAGENTA}║{Fore.WHITE} 1. Start Report Bomb     {Fore.MAGENTA}║{Style.RESET_ALL}")
                print(f"{Fore.MAGENTA}║{Fore.WHITE} 2. Custom Settings       {Fore.MAGENTA}║{Style.RESET_ALL}")
                print(f"{Fore.MAGENTA}║{Fore.WHITE} 3. About                 {Fore.MAGENTA}║{Style.RESET_ALL}")
                print(f"{Fore.MAGENTA}║{Fore.WHITE} 4. Exit                  {Fore.MAGENTA}║{Style.RESET_ALL}")
                print(f"{Fore.MAGENTA}╚═══════════════════════╝{Style.RESET_ALL}")
                
                choice = input(f"\n{Fore.GREEN}[?] {Fore.WHITE}Enter choice: {Fore.CYAN}").strip()
                
                if choice == "1":
                    number = input(f"{Fore.GREEN}[?] {Fore.WHITE}Enter WhatsApp number (with country code): {Fore.CYAN}").strip()
                    if not number.startswith('+'):
                        number = '+' + number
                        
                    thread_count = input(f"{Fore.GREEN}[?] {Fore.WHITE}Threads (default 50): {Fore.CYAN}") or "50"
                    delay = input(f"{Fore.GREEN}[?] {Fore.WHITE}Delay per report (default 0.5s): {Fore.CYAN}") or "0.5"
                    
                    thread_count = int(thread_count)
                    delay = float(delay)
                    
                    self.bomb(number, thread_count, delay)
                    
                elif choice == "2":
                    print(f"{Fore.YELLOW}[!] {Fore.WHITE}Custom settings coming soon!{Style.RESET_ALL}")
                    
                elif choice == "3":
                    print(f"""
{Fore.CYAN}WassiReports v2.0
{Fore.WHITE}• Multi-threaded WhatsApp reporter
• Works in Termux/Android
• Multiple API endpoints
• Real-time stats
• Developed by Wassi Khan

{Fore.GREEN}Usage: python3 wassiReports.py{Style.RESET_ALL}
                    """)
                    
                elif choice == "4":
                    print(f"{Fore.GREEN}[*] {Fore.WHITE}Thanks for using WassiReports! 👋{Style.RESET_ALL}")
                    sys.exit(0)
                    
                else:
                    print(f"{Fore.RED}[!] {Fore.WHITE}Invalid option!{Style.RESET_ALL}")
                    
            except KeyboardInterrupt:
                print(f"\n{Fore.YELLOW}[*] {Fore.WHITE}Goodbye!{Style.RESET_ALL}")
                sys.exit(0)
            except ValueError:
                print(f"{Fore.RED}[!] {Fore.WHITE}Invalid input! Use numbers only.{Style.RESET_ALL}")
            except Exception as e:
                print(f"{Fore.RED}[!] {Fore.WHITE}Error: {str(e)}{Style.RESET_ALL}")

if __name__ == "__main__":
    # Check if running in Termux
    if os.name == 'posix' and 'ANDROID_ROOT' in os.environ:
        print(f"{Fore.GREEN}[✓] Termux detected!{Style.RESET_ALL}")
    
    app = WassiReports()
    app.main_menu()