// Simulation only. Set NETWORK to 1 for a reachable isolated lab broker.
#define NETWORK 0
#include "policy.h"
#include <WiFi.h>
#include <PubSubClient.h>
const int FIELD=1;
const int pins[4]={34,35,32,33}, outputs[2]={26,27};
const char *broker="192.168.10.194";
WiFiClient wifi;
PubSubClient mqtt(wifi);
Valve valves[2];
bool permit[2]={false,false};
unsigned long received[2]={0,0}, last=0, retry=0;
String root=String("smart-irrigation/field")+FIELD+"/";
String zone(int i){return i==0?"zone-a":"zone-b";}
void message(char* topic,byte* payload,unsigned int length){
  for(int i=0;i<2;i++) if(root+"cmd/"+zone(i)==topic){
    permit[i]=length==4 && memcmp(payload,"OPEN",4)==0;
    received[i]=millis();
  }
}
void setup(){
  Serial.begin(115200);
  for(int pin:outputs){pinMode(pin,OUTPUT);digitalWrite(pin,LOW);}
  if(NETWORK){
    WiFi.begin("Wokwi-GUEST","",6);
    mqtt.setServer(broker,1883);
    mqtt.setSocketTimeout(1);
    mqtt.setCallback(message);
  }
}
void loop(){
  unsigned long now=millis();
  if(NETWORK && WiFi.status()==WL_CONNECTED && !mqtt.connected() && now-retry>=4000){
    retry=now;
    if(mqtt.connect((String("farm-sim-")+FIELD).c_str())) mqtt.subscribe((root+"cmd/+").c_str());
  }
  if(NETWORK) mqtt.loop();
  now=millis();
  if(now-last<1000){delay(10);return;}
  last=now;
  float v[4];
  for(int i=0;i<4;i++) v[i]=analogRead(pins[i])*100.0f/4095;
  char body[128];
  snprintf(body,sizeof(body),"{\"zone-a\":[%.1f,%.1f],\"zone-b\":[%.1f,%.1f]}",v[0],v[1],v[2],v[3]);
  Serial.println(body);
  if(NETWORK && mqtt.connected()) mqtt.publish((root+"telemetry").c_str(),body);
  for(int i=0;i<2;i++){
    bool enabled=!NETWORK || (mqtt.connected() && permit[i] && now-received[i]<12000);
    valves[i].step((v[i*2]+v[i*2+1])/2,now,enabled);
    digitalWrite(outputs[i],valves[i].open?HIGH:LOW);
    const char *state=valves[i].open?"OPEN":"CLOSED";
    Serial.printf("%s %s%s\n",zone(i).c_str(),state,valves[i].locked?" (runtime lock)":"");
    if(NETWORK && mqtt.connected())mqtt.publish((root+"state/"+zone(i)).c_str(),state);
  }
}
