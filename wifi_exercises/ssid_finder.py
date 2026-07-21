import subprocess #libreria que une python con la terminal
result = subprocess.check_output("netsh wlan show interfaces",shell=True).decode()
#subprocess... es una funcion que ejecuta un comando en la terminal y nos devuelve lo que escribimos, en este caso netsh wlan show interfaces
#netsh (Herramienta de administracion de red), "wlan show interfaces" le pide a windows que nos muestre los detalles de la tarjeta wifi
#decode lo que hace es decodificar lo que la funcion dio a un string y lo guardamos en result
#check.output solo devuelve el resultado en bytes
for line in result.split("\n"):
#result.split separa la linea de texto en renglones pequeños usando el \n
    if "SSID" in line  and "BSSID" not in line:
#segun las condiciones busca en las lineas si hay un string SSID y no un BSSID, lo que buscamos es mostrar solo el SSID
        print(line)