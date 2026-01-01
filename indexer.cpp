
#include <iostream>
#include <filesystem>
#include <fstream>
#include <unordered_map>
#include <set>
using namespace std;
namespace fs = std::filesystem;

unordered_map<string, set<string>> index;

int main() {
    for (auto& e : fs::recursive_directory_iterator("documents")) {
        if (e.path().extension()==".txt") {
            ifstream f(e.path());
            string w;
            while (f>>w) index[w].insert(e.path().string());
        }
    }
    ofstream out("index.csv");
    out<<"Word,Files\n";
    for (auto&p:index){out<<p.first<<",";for(auto&f:p.second)out<<f<<"|";out<<"\n";}
}
