#include "../../../utils/inputReader.hpp"
#include <iostream>
#include <unordered_map>
#include <string>

using namespace std;

int part2(const vector<string>& input) {
    int newHouses = 1, start_row = 0, start_col = 0, robot_row = 0, robot_col = 0;
    unordered_map<string, int> visited;
    visited[to_string(start_row) + "," + to_string(start_col)] = 1;
    for (size_t i = 0; i < input[0].size(); i++) {
        if (input[0][i] == '>') {
            i % 2 == 0 ? start_col++ : robot_col++;
        } else if (input[0][i] == '<') {
            i % 2 == 0 ? start_col-- : robot_col--;
        } else if (input[0][i] == '^') {
            i % 2 == 0 ? start_row-- : robot_row--;
        } else if (input[0][i] == 'v') {
            i % 2 == 0 ? start_row++ : robot_row++;
        }
        if (i % 2 == 0 && visited.find(to_string(start_row) + "," + to_string(start_col)) == visited.end()) {
            newHouses++;
            visited[to_string(start_row) + "," + to_string(start_col)] = 1;
        }
        if (i % 2 == 1 && visited.find(to_string(robot_row) + "," + to_string(robot_col)) == visited.end()) {
            newHouses++;
            visited[to_string(robot_row) + "," + to_string(robot_col)] = 1;
        }
    }
    return newHouses;
}

int main(int argc, char** argv) {
    if (argc > 1) {
        const vector<string> input = inputReader(argv[1]);
        cout << part2(input) << endl;
        return 0;
    }
}