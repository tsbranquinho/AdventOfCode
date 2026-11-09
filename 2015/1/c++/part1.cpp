#include "../../../utils/inputReader.hpp"
#include <iostream>

using namespace std;

#define LEFT 1
#define RIGHT -1

int part1(const vector<string>& input) {
    int count = 0;
    for (size_t i = 0; i < input.size(); ++i) {
        for (size_t j = 0; j < input[i].size(); j++) {
            if (input[i][j] == '(') {
                count += LEFT;
            } else {
                count += RIGHT;
            }
        }
    }
    return count;
}


int main(int argc, char** argv) {
    if (argc > 1) {
        const vector<string> input = inputReader(argv[1]);
        cout << part1(input) << endl;
        return 0;
    }
}