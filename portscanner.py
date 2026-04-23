import socket
import threading
from tkinter import *
from tkinter import messagebox

def scan_port(ip,port,text_area):
  try:
     sock = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
     sock.settimeout(1)
     if sock.connect_ex((ip,port)) == 0:
       text_area.insert(END,f"[+] Port {port} is OPEN\n")
     sock.close()
  except:
     pass
def start_scan():
  target = entry_ip.get()
  text_result.delete(1.0,END)
  text_result.insert(END,f"Scanning {target}....\n")
  # Scanning ports 1-500 using for speed
  for port in range(1,501):
    t=threading.Thread(target=scan_port,args=(target,port,text_result))
    t.start()

#GUI SETUP
root = Tk()
root.title("Python Port Scanner")
Label(root,text="Enter Target Ip:").pack()
entry_ip=Entry(root)
entry_ip.pack()
Button(root,text="Start Scan",command=start_scan).pack()
text_result=Text(root,height=15,width=40)
text_result.pack()
root.mainloop()
