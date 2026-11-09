#include "../../../utils/inputReader.hpp"
#include <iostream>

using namespace std;

#define LEFT 1
#define RIGHT -1

int part2(const vector<string>& input) {
    int count = 0;
    for (size_t i = 0; i < input.size(); ++i) {
        for (size_t j = 0; j < input[i].size(); j++) {
            if (input[i][j] == '(') {
                count += LEFT;
            } else {
                count += RIGHT;
            }
            if (count == -1) {
                return j + 1;
            }
        }
    }
    return count;
}


int main(int argc, char** argv) {
    if (argc > 1) {
        const vector<string> input = inputReader(argv[1]);
        cout << part2(input) << endl;
        return 0;
    }
}