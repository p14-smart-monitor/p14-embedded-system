
import serial
import time
import re
from urllib.parse import urlencode

# ========================================
# P14 - SMART AIR AND NOISE MONITORING
# PYTHON + ESP8266 + THINGSPEAK
# ========================================

# SERI PORTLAR
ARDUINO_PORT = "COM10"
ESP_PORT = "COM9"

# THINGSPEAK WRITE API KEY
API_KEY = "BURAYA_WRITE_API_KEY"

# GONDERIM ARALIGI
ARALIK = 20


# ========================================
# ESP8266 CEVAP OKUMA
# ========================================

def cevap_oku(esp, sure=2):

    bitis = time.monotonic() + sure
    veri = bytearray()

    while time.monotonic() < bitis:

        if esp.in_waiting:

            veri.extend(
                esp.read(esp.in_waiting)
            )

        else:

            time.sleep(0.03)

    return veri.decode(
        "utf-8",
        errors="replace"
    )


# ========================================
# ESP8266 AT KOMUTU
# ========================================

def komut(esp, metin, sure=2):

    esp.reset_input_buffer()

    esp.write(
        (metin + "\r\n").encode("ascii")
    )

    cevap = cevap_oku(esp, sure)

    print(cevap)

    return cevap


# ========================================
# THINGSPEAK VERI GONDERME
# ========================================

def veri_gonder(esp, hava, ses, alarm):

    parametreler = urlencode({

        "api_key": API_KEY,
        "field1": hava,
        "field2": ses,
        "field3": alarm

    })

    istek = (

        f"GET /update?{parametreler} HTTP/1.1\r\n"
        "Host: api.thingspeak.com\r\n"
        "Connection: close\r\n"
        "\r\n"

    ).encode("ascii")

    # ONCEKI BAGLANTIYI KAPAT
    komut(
        esp,
        "AT+CIPCLOSE",
        0.5
    )

    # TCP BAGLANTISI KUR
    cevap = komut(

        esp,
        'AT+CIPSTART="TCP","api.thingspeak.com",80',
        6

    )

    if "CONNECT" not in cevap:

        print("TCP baglantisi kurulamadi.")
        return False

    # GONDERIM BOYUTU
    cevap = komut(

        esp,
        f"AT+CIPSEND={len(istek)}",
        1

    )

    if ">" not in cevap:

        print("CIPSEND hatasi.")
        return False

    # HTTP ISTEGINI GONDER
    esp.write(istek)

    cevap = cevap_oku(esp, 8)

    print(cevap)

    if "SEND OK" not in cevap:

        print("SEND OK alinamadi.")
        return False

    if "200 OK" not in cevap:

        print("HTTP 200 OK alinamadi.")
        return False

    # THINGSPEAK KAYIT NUMARASI
    eslesme = re.search(

        r"\r\n\r\n(\d+)(?:\r\n|CLOSED|$)",
        cevap

    )

    if eslesme:

        kayit_no = int(
            eslesme.group(1)
        )

        if kayit_no > 0:

            print(
                "THINGSPEAK KAYIT NO:",
                kayit_no
            )

            return True

    print("Kayit dogrulanamadi.")

    return False


# ========================================
# ANA PROGRAM
# ========================================

try:

    with serial.Serial(

        ARDUINO_PORT,
        9600,
        timeout=0.2

    ) as arduino, serial.Serial(

        ESP_PORT,
        115200,
        timeout=0.2,
        write_timeout=3

    ) as esp:

        time.sleep(3)

        arduino.reset_input_buffer()

        print("Arduino baglandi.")
        print("ESP8266 baglandi.")

        # ESP8266 BAGLANTI TESTI
        if "OK" not in komut(esp, "AT"):

            raise RuntimeError(
                "ESP8266 cevap vermiyor."
            )

        komut(
            esp,
            "AT+CIPMUX=0"
        )

        # BEKLEYEN ALARMLAR
        bekleyen_ses = False
        bekleyen_hava = False

        # SON GONDERIM ZAMANI
        son_gonderim = 0

        # SON SENSOR DEGERLERI
        hava = 0
        ses = 0
        alarm = 0

        print("P14 SISTEM BASLADI")

        while True:

            satir = arduino.readline().decode(

                "utf-8",
                errors="ignore"

            ).strip()

            if not satir.startswith("DATA:"):

                continue

            try:

                degerler = satir[5:].split(",")

                if len(degerler) != 3:

                    continue

                hava = int(degerler[0])
                ses = int(degerler[1])
                alarm = int(degerler[2])

                if not (

                    0 <= hava <= 1023
                    and ses in (0, 1)
                    and alarm in (0, 1, 2)

                ):

                    continue

            except ValueError:

                continue

            # --------------------------------
            # KISA SES OLAYINI HAFIZADA TUT
            # --------------------------------

            if ses == 1:

                bekleyen_ses = True

            # --------------------------------
            # HAVA ALARMINI HAFIZADA TUT
            # --------------------------------

            if alarm == 2:

                bekleyen_hava = True

            print(

                f"Hava: {hava} | "
                f"Ses: {ses} | "
                f"Alarm: {alarm}"

            )

            # --------------------------------
            # THINGSPEAK GONDERIMI
            # --------------------------------

            if (

                time.monotonic() - son_gonderim
                >= ARALIK

            ):

                son_gonderim = time.monotonic()

                # HAVA ALARMI ONCELIKLI
                if bekleyen_hava:

                    gonderilecek_alarm = 2

                elif bekleyen_ses:

                    gonderilecek_alarm = 1

                else:

                    gonderilecek_alarm = alarm

                gonderilecek_ses = (

                    1 if bekleyen_ses else ses

                )

                print(
                    "\nThingSpeak'e gonderiliyor..."
                )

                print(

                    "Gonderilen:",
                    hava,
                    gonderilecek_ses,
                    gonderilecek_alarm

                )

                basarili = veri_gonder(

                    esp,
                    hava,
                    gonderilecek_ses,
                    gonderilecek_alarm

                )

                if basarili:

                    # BASARILI GONDERIM
                    # BEKLEYEN OLAYLARI TEMIZLE
                    bekleyen_ses = False
                    bekleyen_hava = False

                    print(
                        "3 ALAN KAYDEDILDI!\n"
                    )

                else:

                    print(
                        "Alarm hafizada tutuluyor.\n"
                    )

except KeyboardInterrupt:

    print("\nProgram durduruldu.")

except Exception as hata:

    print("\nHATA:", hata)
