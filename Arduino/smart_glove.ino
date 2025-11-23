const int flexPins[5] = {A0, A1, A2, A3, A4};  
const int outputPins[5] = {2, 3, 4, 5, 6};     
int threshold = 500;

void setup() {
  for (int i = 0; i < 5; i++) {
    pinMode(outputPins[i], OUTPUT);
  }
  Serial.begin(9600);
}

void loop() {
  for (int i = 0; i < 5; i++) {
    int value = analogRead(flexPins[i]);
    int logic = (value > threshold) ? 1 : 0; 
    digitalWrite(outputPins[i], logic);
  }
  delay(100);
}
