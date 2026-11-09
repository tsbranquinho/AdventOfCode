#include "../../../utils/inputReader.hpp"
#include <iostream>

using namespace std;

int part2(const vector<string>& input) {
    int sum = 0;
    for (size_t i = 0; i < input.size(); i++) {
        int l, w, h;
        sscanf(input[i].c_str(), "%dx%dx%d", &l, &w, &h);
        sum += min(min(2*(w+l), 2*(l+h)), 2*(h+w)) + l*w*h;
    }
    return sum;
}

int main(int argc, char** argv) {
    if (argc > 1) {
        const vector<string> input = inputReader(argv[1]);
        cout << part2(input) << endl;
        return 0;
    }
}