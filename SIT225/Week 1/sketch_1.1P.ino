int x;
int led = 2;


void setup() {
  Serial.begin(9600);  // set baud rate
  pinMode(2, OUTPUT);
}

void loop() {
  while (!Serial.available()) {} // wait for data to arrive

  // read string data from Serial
  x = Serial.readString().toInt();

  for(int i = 0; i < x; i++) {
    // blink the LED x amount of times
    digitalWrite(2, HIGH);  
    delay(500);              // wait for half a second
    digitalWrite(2, LOW);   
    delay(500);              // wait for half a second
  }

  Serial.print("Arduino sends: ");  
  
  // print the value of x to Serial
  Serial.println(x);  

  // Push the data through serial channel.
  Serial.flush();  
}