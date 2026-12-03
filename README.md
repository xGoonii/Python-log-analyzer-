# Python-log-analyzer-
This project is a basic log analyzer. 
The program will take in log data line by line, checking each event it will look for login failed/ login success, each failed login will be tagged and counted, only failed IP logins will be stored and the failure count from that IP Address, Lastly it will print out a report once the loop finishes 

# How to use

>[!NOTE]
>You will send upload your log with a format of<br/>
\
>10:00 LOGIN_FAILED user=alex ip=192.0.2.50\
>10:01 LOGIN_SUCCESS user=maya ip=192.0.2.10\
>10:02 LOGIN_FAILED user=jordan ip=192.0.2.30

- Once you confirm that the format is correct, you will run the LOGGER.
- The file must be in the same folder as the LOGGER.
- The terminal will then ask the user to enter the file name.
- during the scanning process the program will run through the log line by line.
- The output will then run you a quick report on the scanned logs.

The result of the report will tell you how many logins FAILED, how many logs DIDN'T have ips to log, and 
also have it your ips that were logged as well as the amount of times that certain ip failed.(numbered from greatest to least amount of failed attempts)


*still an ongoing project and will add more features*
