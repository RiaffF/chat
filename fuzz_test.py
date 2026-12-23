import socket
import time

TARGET_IP = "127.0.0.1"  
UDP_PORT = 49500
TCP_PORT = 49500

print("[*] Тест устойчивости")
print("[*] Отправка мусора в UDP (порт 49500)...")

udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# 1. Пустой пакет
udp.sendto(b"", (TARGET_IP, UDP_PORT))
print("  [1/4] Пустой UDP-пакет отправлен")
time.sleep(0.5)

# 2. Строка без сигнатуры ITTOP
udp.sendto(b"TRASH_DATA_NO_SIGNATURE", (TARGET_IP, UDP_PORT))
print("  [2/4] UDP без ITTOP отправлен")
time.sleep(0.5)

# 3. Строка с нехваткой разделителей | (только 4 поля вместо 6)
udp.sendto(b"ITTOP|1|HELLO|1205", (TARGET_IP, UDP_PORT))
print("  [3/4] UDP с нехваткой полей отправлен")
time.sleep(0.5)

# 4. Корректный HELLO, но с мусором в payload
udp.sendto(b"ITTOP|1|HELLO|9999|Bad|GARBAGE_DATA", (TARGET_IP, UDP_PORT))
print("  [4/4] UDP с мусором в payload отправлен")
udp.close()

time.sleep(1)

print("[*] Отправка мусора в TCP (порт 49500)...")

# 5. TCP-поток без символа \n (программа должна ждать и отбросить по таймауту)
tcp = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
tcp.connect((TARGET_IP, TCP_PORT))
tcp.send(b"ITTOP|1|MSG|1205|Ivan|No newline here")
print("  [5/5] TCP без \\n отправлен (ожидание таймаута 2 сек...)")
time.sleep(3)
tcp.close()

time.sleep(3)

print("[+] Тест завершён!")
print("[+] Если не упал и продолжает работать — устойчивость подтверждена.")