failed_count = 0            #count for amount of "failed" times
failures_by_ip = {}     #count for certain IPs
no_ip = 0
file_path = input("Enter the path to your file ").strip()
try:
    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:       #for loop that'll go thru each line and check for "failed"
            if "LOGIN_FAILED" in line: 
                failed_count += 1 
                parts = line.split()     #splits the text into sections 
                for part in parts:
                    if part.startswith("ip="):
                        ip_address = part.split("=", 1)[1]
                        if ip_address:
                            current_count = failures_by_ip.get(ip_address, 0)
                            failures_by_ip[ip_address] = current_count + 1
                            break
except FileNotFoundError:
    print("Error: That file could not be found. Check the path and try againn")
except PermissionError:
    print("Error: You do not have permission to read this file.")
else:
    with_ip = sum(failures_by_ip.values())
    no_ip = failed_count - with_ip


    print(f"Total failed logins: {failed_count}")
    print(f"Failed logins without ip: {no_ip}")

    sorted_ips = sorted(failures_by_ip.items(), key =lambda pair: pair[1],reverse=True)

    for ip, count in failures_by_ip.items(): # .items() allows for the loop to grab 'ip', and 'count'" 
        print(ip, count)