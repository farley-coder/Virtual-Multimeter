const int voltagepin = A1;

const float R1 = 10000.0;
const float R2 = 10000.0;

void setup() {
    Serial.begin(9600);
    pinMode(voltagepin, INPUT);
}

void loop() {

    int adcvalue = analogRead(voltagepin);

    float adcvoltage = adcvalue * (5.0 / 1023.0);

    float voltage = adcvoltage * ((R1 + R2) / R2);

    Serial.print("voltage:");
    Serial.println(voltage, 2);

    delay(100);
}
