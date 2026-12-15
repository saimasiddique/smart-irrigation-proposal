#pragma once
struct Valve {
  bool open=false, locked=false;
  unsigned long start=0;
  void step(float avg,unsigned long now,bool allowed=true){
    if(open && now-start>=60000UL) locked=true;
    if(avg>=45 && avg<=100) locked=false;
    if(!(avg>=0 && avg<=100) || locked || !allowed || avg>=45) open=false;
    else if(!open && avg<=30){open=true;start=now;}
  }
};
