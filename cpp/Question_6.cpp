//Write a program to represent a sparse using arrays [6]

#include <iostream>

using namespace std;

int main() {
    int sparseMatrix[4][4] = {
        {0, 0, 3, 0},
        {0, 0, 0, 0},
        {0, 5, 0, 0},
        {0, 0, 0, 1}
    };

    int nonZeroCount = 0;
    for(int i = 0; i < 4; i++)
        for(int j = 0; j < 4; j++)
            if(sparseMatrix[i][j] != 0)
                nonZeroCount++;

    int compact[3][10];
    compact[0][0] = 4; 
    compact[1][0] = 4; 
    compact[2][0] = nonZeroCount;

    int k = 1;
    for(int i = 0; i < 4; i++) {
        for(int j = 0; j < 4; j++) {
            if(sparseMatrix[i][j] != 0) {
                compact[0][k] = i;
                compact[1][k] = j;
                compact[2][k] = sparseMatrix[i][j];
                k++;
            }
        }
    }

    cout << "Row\tCol\tValue\n";
    for(int j = 1; j <= nonZeroCount; j++) {
        cout << compact[0][j] << "\t" << compact[1][j] << "\t" << compact[2][j] << endl;
    }
    return 0;
}