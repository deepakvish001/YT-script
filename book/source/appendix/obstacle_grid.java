import java.util.Arrays;

class ObstacleGrid {
    static long numberOfUniquePaths(int[][] matrix) {
        if (matrix == null || matrix.length == 0
                || matrix[0].length == 0) {
            return 1;
        }
        // Initialize a `numberOfRows * numberOfColumns` matrix of -1s
        long[][] previousResults =
            new long[matrix.length][matrix[0].length];
        for (long[] row : previousResults) {
            Arrays.fill(row, -1);
        }
        return numberOfUniquePathsHelper(matrix, 0, 0,
                                         previousResults);
    }

    static long numberOfUniquePathsHelper(int[][] matrix, int row,
                                          int column,
                                          long[][] previousResults) {
        int numberOfRows = matrix.length;
        if (row >= numberOfRows) {
            return 0;
        }
        int numberOfColumns = matrix[row].length;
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
        if (row == numberOfRows - 1
                && column == numberOfColumns - 1) {
            return 1;
        }
        long uniquePaths = 0;
        uniquePaths += numberOfUniquePathsHelper(
            matrix, row + 1, column, previousResults);
        uniquePaths += numberOfUniquePathsHelper(
            matrix, row, column + 1, previousResults);
        // Store the computed results so we can reuse the value!
        previousResults[row][column] = uniquePaths;
        return uniquePaths;
    }
}
