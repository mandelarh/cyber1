import pandas as pd
import re
from datetime import datetime
from tabulate import tabulate

def parse_logs(file_path):
    df = pd.read_csv(file_path)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    return df

def detect_iocs(df):
    alerts = []
    for index, row in df.iterrows():

        if re.search(r'failed login', row[' event'], re.IGNORECASE) and\
            df [df[' ip'] == row[' ip']][' event'].str.contains('failed').count() > 4:
            alerts.append({'IP': row[' ip'], 'Alert':'Brute Force Attempt', 'Risk': 'High', 'MITRE Tactic': 'Credential Acsess'})
            # add more detections

        if re.search(r'outbound connection.*suspicious', row[' event'], re.IGNORECASE):
            alerts.append({'IP': row[' ip'], 'Alert': 'Suspicious Outbound Connection', 'Risk': 'High',
                           'MITRE Tactic': 'Command & Control'})

        if re.search(r'file modification.*/etc/passwd', row[' event'], re.IGNORECASE):
            alerts.append({'IP': row[' ip'], 'Alert': 'Critical System File Modification', 'Risk': 'Critical',
                           'MITRE Tactic': 'Persistence'})

        if re.search(r'Unusual.*High.*Cpu', row[' event'], re.IGNORECASE):
            alerts.append({'IP': row[' ip'], 'Alert': 'Resource Hijacking/Malware Activity', 'Risk': 'Medium',
                           'MITRE Tactic': 'Impact'})

    #print('Alerts:')
    #print(alerts)

    return pd.DataFrame(alerts)



def generate_report(alerts):
    if not alerts.empty:
        print('Generating report...')
        print(tabulate(alerts, headers='keys', tablefmt='grid'))
        print("\nRecomendations: Enable logging levels to capture more details and apply network segmentation.")
        if any('Outbound Connection' in alert for alert in alerts['Alert']):
            print("Block known malicious domains and monitor outbound traffic.")

        if any('File Modification' in alert for alert in alerts['Alert']):
            print("Protect critical system files and monitor for unauthorized changes.")

        if any('CPU Usage' in alert for alert in alerts['Alert']):
            print("Investigate high resource usage and scan for malware.")

        if any('Registry' in alert for alert in alerts['Alert']):
            print("Monitor registry changes and implement endpoint protection.")


#usage
logs_df = parse_logs('sample_logs.csv')
alerts = detect_iocs(logs_df)
print(generate_report(alerts))

