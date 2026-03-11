import Jetson.GPIO as GPIO
import time

FLOAT_PIN = 17 

def setup():
    GPIO.setup(FLOAT_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)
    print("Sistem Deteksi Air Aktif. Tekan Ctrl+C untuk keluar.\n")

def loop():
    try:
        while True:
            # Membaca status pin (LOW / 0 berarti air penuh/pelampung naik)
            status_air = GPIO.input(FLOAT_PIN)
            
            if status_air == GPIO.LOW:
                print("Air TERDETEKSI / Level Tinggi")
            else:
                print("Air RENDAH")
                
            time.sleep(0.5) # Jeda 500ms
            
    except KeyboardInterrupt:
        print("\nProgram dihentikan.")
        GPIO.cleanup()
		
if __name__ == '__main__':
    setup()
    loop()
