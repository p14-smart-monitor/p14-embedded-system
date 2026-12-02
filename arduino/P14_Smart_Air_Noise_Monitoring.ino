
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

// ========================================
// P14 - SMART AIR AND NOISE MONITORING
// ARDUINO UNO
// ========================================

// OLED EKRAN
#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64

Adafruit_SSD1306 display(
  SCREEN_WIDTH,
  SCREEN_HEIGHT,
  &Wire,
  -1
);

// PIN TANIMLARI
const int MQ135_PIN = A0;
const int SES_PIN = 3;

const int YESIL_LED = 8;
const int SARI_LED = 9;
const int KIRMIZI_LED = 10;

const int BUZZER_PIN = 6;

// DENEYSEL HAVA ALARM ESIKLERI
const int HAVA_ESIK = 250;
const int HAVA_DONUS = 240;

// SES ALARMI SURESI (200 ms)
const unsigned long SES_SURESI = 200;

// DURUM DEGISKENLERI
bool havaUyarisi = false;
bool oledHazir = false;

unsigned long sonSesZamani = 0;
bool sesAlgilandi = false;

// ========================================
// BASLANGIC
// ========================================

void setup() {

  Serial.begin(9600);

  pinMode(SES_PIN, INPUT);

  pinMode(YESIL_LED, OUTPUT);
  pinMode(SARI_LED, OUTPUT);
  pinMode(KIRMIZI_LED, OUTPUT);

  pinMode(BUZZER_PIN, OUTPUT);

  digitalWrite(YESIL_LED, LOW);
  digitalWrite(SARI_LED, LOW);
  digitalWrite(KIRMIZI_LED, LOW);

  noTone(BUZZER_PIN);

  Wire.begin();

  oledHazir = display.begin(
    SSD1306_SWITCHCAPVCC,
    0x3C
  );

  if (oledHazir) {

    display.clearDisplay();
    display.setTextColor(SSD1306_WHITE);
    display.setTextSize(1);

    display.setCursor(0, 0);
    display.println("P14 SISTEM BASLADI");

    display.display();

  } else {

    Serial.println("OLED BASLATILAMADI");

  }

  delay(1000);
}

// ========================================
// ANA DONGU
// ========================================

void loop() {

  // --------------------------------------
  // 1. MQ135 HAVA SENSORU
  // --------------------------------------

  long toplam = 0;

  for (int i = 0; i < 10; i++) {

    toplam += analogRead(MQ135_PIN);
    delay(10);

  }

  int hava = toplam / 10;

  // --------------------------------------
  // 2. HAVA ALARMI
  // --------------------------------------

  if (!havaUyarisi && hava >= HAVA_ESIK) {

    havaUyarisi = true;

  }

  if (havaUyarisi && hava <= HAVA_DONUS) {

    havaUyarisi = false;

  }

  // --------------------------------------
  // 3. SES SENSORU
  // --------------------------------------

  if (digitalRead(SES_PIN) == LOW) {

    sonSesZamani = millis();
    sesAlgilandi = true;

  }

  bool sesUyarisi =
    sesAlgilandi &&
    (millis() - sonSesZamani < SES_SURESI);

  // --------------------------------------
  // 4. ALARM DURUMU
  // 0 = NORMAL
  // 1 = SES ALARMI
  // 2 = HAVA ALARMI
  // --------------------------------------

  int alarm = 0;

  if (havaUyarisi) {

    alarm = 2;

  } else if (sesUyarisi) {

    alarm = 1;

  }

  // --------------------------------------
  // 5. LED KONTROLU
  // --------------------------------------

  digitalWrite(
    YESIL_LED,
    alarm == 0 ? HIGH : LOW
  );

  digitalWrite(
    SARI_LED,
    alarm == 1 ? HIGH : LOW
  );

  digitalWrite(
    KIRMIZI_LED,
    alarm == 2 ? HIGH : LOW
  );

  // --------------------------------------
  // 6. BUZZER KONTROLU
  // --------------------------------------

  if (alarm == 2) {

    if ((millis() / 1000) % 2 == 0) {

      tone(BUZZER_PIN, 2000);

    } else {

      noTone(BUZZER_PIN);

    }

  } else {

    noTone(BUZZER_PIN);

  }

  // --------------------------------------
  // 7. OLED EKRAN
  // --------------------------------------

  if (oledHazir) {

    display.clearDisplay();
    display.setTextSize(1);
    display.setCursor(0, 0);

    display.println("P14 AIR & NOISE");
    display.println("----------------");

    display.print("Hava: ");
    display.println(hava);

    display.print("Ses: ");
    display.println(sesUyarisi ? 1 : 0);

    display.print("Alarm: ");
    display.println(alarm);

    display.println("----------------");

    if (alarm == 2) {

      display.println("HAVA UYARISI!");

    } else if (alarm == 1) {

      display.println("SES ALGILANDI!");

    } else {

      display.println("NORMAL");

    }

    display.display();

  }

  // --------------------------------------
  // 8. PYTHON'A SERI VERI GONDER
  // DATA:HAVA,SES,ALARM
  // --------------------------------------

  Serial.print("DATA:");

  Serial.print(hava);
  Serial.print(",");

  Serial.print(sesUyarisi ? 1 : 0);
  Serial.print(",");

  Serial.println(alarm);

  delay(100);

}
