#include <stdint.h>
long lzs(const uint8_t*d,long n,uint8_t*o,long cap){long p=0,q=0;while(p<n){int c=d[p++];for(int b=0;b<8&&p<n;b++){if(c>>b&1){if(q>=cap)return -1;o[q++]=d[p++];}else{if(p+1>=n){p=n;break;}int a=d[p]|(d[p+1]&0xf0)<<4,L=(d[p+1]&15)+3;p+=2;long k=(q-18-a)&0xfff;if(!k)k=4096;if(q+L>cap)return -1;while(L--){o[q]=q>=k?o[q-k]:0;q++;}}}}return q;}
