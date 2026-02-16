import nmap
from colorama import Fore, Style
import datetime

print(Fore.GREEN + "=== Network Vulnerability Scanner ===" + Style.RESET_ALL)

# target input
target = input("Enter target IP or website (example: scanme.nmap.org): ")

# create scanner
scanner = nmap.PortScanner()

print(Fore.YELLOW + "\nScanning target... please wait\n" + Style.RESET_ALL)

# scan command
scanner.scan(target, '1-1024')

open_ports = []

for host in scanner.all_hosts():
    print(Fore.CYAN + f"\nHost: {host}" + Style.RESET_ALL)
    print(f"State: {scanner[host].state()}")

    for proto in scanner[host].all_protocols():
        print(Fore.MAGENTA + f"\nProtocol: {proto}" + Style.RESET_ALL)

        ports = scanner[host][proto].keys()
        for port in ports:
            state = scanner[host][proto][port]['state']
            service = scanner[host][proto][port]['name']

            if state == "open":
                open_ports.append(port)
                print(Fore.RED + f"Port {port} OPEN | Service: {service}" + Style.RESET_ALL)

# save report
report_name = "scan_report.txt"
with open(report_name, "w") as file:
    file.write(f"Scan Report for {target}\n")
    file.write(f"Date: {datetime.datetime.now()}\n\n")

    for port in open_ports:
        file.write(f"Open Port Found: {port}\n")

print(Fore.GREEN + f"\nScan complete! Report saved as {report_name}" + Style.RESET_ALL)
