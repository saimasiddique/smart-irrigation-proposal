#include "../wokwi/policy.h"
#include <cassert>
int main(){
 Valve v;
 v.step(25,0); assert(v.open);
 v.step(35,100); assert(v.open);
 v.step(35,60000); assert(!v.open && v.locked);
 v.step(22,61000); assert(!v.open);
 v.step(66,62000); assert(!v.locked);
 v.step(20,63000,false); assert(!v.open);
 v.step(20,64000); assert(v.open);
 v.step(45,65000); assert(!v.open);
}
