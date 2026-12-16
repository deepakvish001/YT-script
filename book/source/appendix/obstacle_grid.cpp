#include <vector>

using Matrix = std::vector<std::vector<int>>;
using Memo = std::vector<std::vector<long long>>;

long long numberOfUniquePathsHelper(const Matrix& matrix, int row,
                                    int column,
                                    Memo& previousResults) {
    int numberOfRows = matrix.size();
    if (row >= numberOfRows) {
        return 0;
    }
    int numberOfColumns = matrix[row].size();
    if (column >= numberOfColumns) {
        return 0;
    }
    if (matrix[row][column] == 1) {
        return 0;
    }
    // If `previousResults` already has a value, return it.
    if (previousResults[row][column] != -1) {
        return previousResults[row][column];
    }
    if (row == numberOfRows - 1 && column == numberOfColumns - 1) {
        return 1;
    }
    long long uniquePaths = 0;
    uniquePaths += numberOfUniquePathsHelper(
        matrix, row + 1, column, previousResults);
    uniquePaths += numberOfUniquePathsHelper(
        matrix, row, column + 1, previousResults);
    // Store the computed results so we can reuse the value!
    previousResults[row][column] = uniquePaths;
    return uniquePaths;
}

long long numberOfUniquePaths(const Matrix& matrix) {
    if (matrix.empty() || matrix[0].empty()) {
        return 1;
    }
    // Initialize a `numberOfRows * numberOfColumns` matrix of -1s
    Memo previousResults(
        matrix.size(), std::vector<long long>(matrix[0].size(), -1));
    return numberOfUniquePathsHelper(matrix, 0, 0, previousResults);
}
