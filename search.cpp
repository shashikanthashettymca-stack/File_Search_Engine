
#include <iostream>
#include <fstream>
using namespace std;
int main(int c,char*v[]){
    ifstream f("index.csv");string l;
    while(getline(f,l))if(l.rfind(string(v[1])+",",0)==0)cout<<l;
}
