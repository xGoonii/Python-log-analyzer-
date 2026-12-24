import ipaddress

def extract_ip(line): #extract function to grab the log file 
    for part in line.split():
        if part.startswith("ip="):
            ip_address = part.split("=", 1)[1]
            if ip_address:
                return ip_address
    return None

def validate_ip(ip_address):
    try: 
        ipaddress.ip_address(ip_address)
        return True
    except ValueError:
        return False 


def classify_attempts(count):
    if count < 5:
        return "LOW"
    elif count < 10:
        return "REVIEW"
    elif count < 20:
        return "HIGH"
    else:
        return "CRITICAL"
        
def main():
        missing_ip = 0
        invalid_ip = 0
        failed_count = 0            #count for amount of "failed" times
        failures_by_ip = {}     #count for certain IPs
        file_path = input("Enter the path to your file: ").strip()
        print("\n")
        try: 
            with open(file_path, "r", encoding="utf-8") as file:
                for line in file:       #for loop that'll go thru each line and check for "failed"
                    if "LOGIN_FAILED" in line: 
                        failed_count += 1 
                        ip_address = extract_ip(line)
                        if ip_address is None:
                            missing_ip += 1
                        elif validate_ip(ip_address):
                            current_count = failures_by_ip.get(ip_address, 0)
                            failures_by_ip[ip_address] = current_count + 1 
                        else:
                            invalid_ip += 1

        except FileNotFoundError: 
            print("Error: That file could not be found. Check the path and try again")
        except PermissionError:
            print("Error: You do not have permission to read this file.")
        else:
                with_ip = sum(failures_by_ip.values()) # adding all the logs with or without ips 
                unique_ips = len(failures_by_ip) 
                
                print(f"=" * 8, "LOGIN ANALYSIS REPORT", "=" * 8)
                print(f"\nTotal failed logins: {failed_count}") # prints TOTAL failed logs
                print(f"Failed logins with valid IP: {with_ip}")
                print(f"Failed logins with invalid IP: {invalid_ip}")
                print(f"Failed logins without IP: {missing_ip}") # prints out log WITH ip 
                print(f"Unique IP Addresses: {unique_ips} \n")
                sorted_ips = sorted(failures_by_ip.items(), key =lambda pair: pair[1],reverse=True) # sorts ips in decending order 
                print(f"{'IP Address':<15} {'Attempts':<15} {'Severity':<15}")
                print(f"-" * 40)
                
                for ip, count in sorted_ips: # for loop to read logs with ip 
                    severity = classify_attempts(count)
                    print(f"{ip:<15} {count:<15} {severity:<15}")
if __name__ == "__main__":
    main()
    