import socket
import threading
from queue import Queue
import time

socket.setdefaulttimeout(0.7)

print_lock = threading.Lock()
q = Queue()


def get_service(port):
    try:
        return socket.getservbyport(port)
    except:
        return "unknown"


def portscan(host, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = s.connect_ex((host, port))

        if result == 0:
            service = get_service(port)
            with print_lock:
                print(f"[OPEN] {port} → {service}")

        s.close()

    except:
        pass


def worker(host):
    while True:
        port = q.get()
        if port is None:
            break

        portscan(host, port)
        q.task_done()


def main():
    target = input("Enter target IP or hostname: ")
    host = socket.gethostbyname(target)

    num_threads = int(input("Enter number of threads (e.g. 100–200): "))
    number_ports = int(input("Enter number of ports to scan: "))

    start = time.time()


    threads = []
    for _ in range(num_threads):
        t = threading.Thread(target=worker, args=(host,), daemon=True)
        t.start()
        threads.append(t)

    for port in range(1, number_ports + 1):
        q.put(port)
    q.join()

    for _ in range(num_threads):
        q.put(None)

    for t in threads:
        t.join()

    print(f"Scan completed in {time.time() - start:.2f} seconds")


if __name__ == "__main__":
    main()

# socket.getservbyport(port)
# socket.getservbyport()