#include "../../../utils/inputReader.hpp"
#include <iostream>

using namespace std;

int part1(const vector<string>& input) {
    int sum = 0;
    for (size_t i = 0; i < input.size(); i++) {
        int l, w, h;
        sscanf(input[i].c_str(), "%dx%dx%d", &l, &w, &h);
        sum += 2*l*w + 2*w*h + 2*h*l + min(min(l*w, w*h), h*l);
    }
    return sum;
}

int main(int argc, char** argv) {
    if (argc > 1) {
        const vector<string> input = inputReader(argv[1]);
        cout << part1(input) << endl;
        return 0;
    }
}