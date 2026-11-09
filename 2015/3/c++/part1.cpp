#include "../../../utils/inputReader.hpp"
#include <iostream>
#include <unordered_map>
#include <string>

using namespace std;

int part1(const vector<string>& input) {
    int newHouses = 1, start_row = 0, start_col = 0;
    unordered_map<string, int> visited;
    visited[to_string(start_row) + "," + to_string(start_col)] = 1;
    for (size_t i = 0; i < input[0].size(); i++) {
        if (input[0][i] == '>') {
            start_col++;
        } else if (input[0][i] == '<') {
            start_col--;
        } else if (input[0][i] == '^') {
            start_row--;
        } else if (input[0][i] == 'v') {
            start_row++;
        }
        if (visited.find(to_string(start_row) + "," + to_string(start_col)) == visited.end()) {
            newHouses++;
            visited[to_string(start_row) + "," + to_string(start_col)] = 1;
        }
    }
    return newHouses;
}

int main(int argc, char** argv) {
    if (argc > 1) {
        const vector<string> input = inputReader(argv[1]);
        cout << part1(input) << endl;
        return 0;
    }
}