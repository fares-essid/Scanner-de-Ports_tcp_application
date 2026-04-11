import socket 
import threading
from queue import Queue
import time

socket.setdefaulttimeout(1)
print_lock=threading.Lock() #so it doesn't print out of order
thread=Queue()


def portscan(host,port):
    s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    try :
        connection =s.connect_ex((host,port))
        with print_lock:
            print(f'{port} port is open')
        connection.close()
    except:
        print(f'{port} port is closed')
        pass

def thread(h):
    port_to_scan=thread.get()
    portscan(h,port_to_scan)
    thread.task_done()


def main():
    target=input('enter the ip of the target os hostname ')
    host=socket.gethostbyname(target)
    amount_of_threads=input('enter the amount of thread recommended 200')
    number_ports = input('enter the amount of port you want to scan')
    startime=time.time()

    for port in range(int(number_ports)):
        t=threading.Thread(target=thread ,args=(host,),daemon=True)
        t.start()
    
    for ports in range(1,int(number_ports)):
        thread.put(ports)

    thread.join()
    total_run_time=float('%0.2f'%(time.time()-startime))
    print(f'total run time is {total_run_time}')

if __name__ == "__main__":
    main()

# socket.getservbyport(port)
# socket.getservbyport()