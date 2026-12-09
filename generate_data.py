import csv, random
from pathlib import Path
ROOT=Path(__file__).parent
# Independent issue families; variants of a family never cross evaluation splits.
ISSUES={
'Network':['VPN tunnel drops during remote work','Wi-Fi signal disappears in meeting room','DNS cannot resolve internal hostname','proxy rejects web traffic','ethernet adapter loses network link','router packet loss causes slow connection','wireless access point fails to connect','VPN certificate prevents tunnel connection','network firewall blocks outbound traffic','Wi-Fi authentication fails on office network','DNS resolver returns incorrect address','network latency spikes across branch connection'],
'Access':['password reset link expired','account locked after login attempts','MFA verification code rejected','portal permission denied for user role','SSO authentication loops at login','account provisioning missing employee role','access token expired during sign in','password change rejected by identity policy','MFA authenticator lost after phone replacement','login account disabled after leave','user permission missing for shared resource','SSO identity provider rejects credentials'],
'Email':['Outlook crashes opening inbox','mailbox quota prevents receiving email','email stuck in outbox','calendar meeting invitation not delivered','mail attachment cannot open in Outlook','spam filter quarantines legitimate email','mail sync delayed on mobile','shared mailbox missing from Outlook','email forwarding rule not working','calendar availability missing in Outlook','mail delivery bounced by recipient server','email signature missing from outgoing messages'],
'Hardware':['laptop battery does not charge','monitor screen flickers continuously','keyboard keys fail to respond','printer paper jams repeatedly','mouse pointer stops moving','webcam device not detected','laptop disk makes clicking noise','headset microphone produces static','laptop power adapter overheats','external monitor shows no display','printer toner cartridge not recognized','keyboard USB connector physically damaged'],
'Application':['audit application freezes on startup','software update fails during installation','application crashes when opening file','report export fails in dashboard','dashboard page renders blank','form submission error in application','software installation wizard exits','application license expired','report filter produces incorrect totals','application menu button does not respond','software configuration fails to save','dashboard report download returns error'],
'Infrastructure':['production database unavailable','server disk capacity exhausted','backup job fails overnight','database query timeout on server','virtual machine host unreachable','storage volume offline in data center','server CPU overloaded','database replication lag increasing','server memory exhausted under load','backup restore fails on storage cluster','database connection pool exhausted','virtual machine fails to boot on host']}
FRAMES=['{issue}.','Please investigate: {issue}.','Since this morning, {issue}. Can you help?','Employee reports {issue} after restart.','Support needed because {issue}.','During routine work, {issue}.','Recurring issue: {issue}.','Observed today: {issue}.']
def generate():
 rows=[]
 for cat,issues in ISSUES.items():
  for i,issue in enumerate(issues):
   for frame in FRAMES:
    rows.append([f'T{len(rows)+1:04}',frame.format(issue=issue),cat,f'{cat}-{i:02}'])
 with (ROOT/'data/tickets.csv').open('w',newline='',encoding='utf8') as f:
  w=csv.writer(f);w.writerow(['id','text','category','scenario']);w.writerows(rows)
if __name__=='__main__':generate()
