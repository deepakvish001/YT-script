#include <vector>

std::vector<int> findMissingNumbers(std::vector<int>& numbers) {
    int i = 0;
    while (i < (int)numbers.size()) {
        int currentNumber = numbers[i];
        if (currentNumber == i + 1) {
            i++;
        } else if (numbers[currentNumber - 1] == currentNumber) {
            i++;
        } else {
            int previousNumber = numbers[currentNumber - 1];
            numbers[currentNumber - 1] = currentNumber;
            numbers[i] = previousNumber;
        }
    }
    std::vector<int> missingNumbers;
    for (i = 0; i < (int)numbers.size(); i++) {
        int currentNumber = numbers[i];
        if (currentNumber != i + 1) {
            missingNumbers.push_back(i + 1);
        }
    }
    return missingNumbers;
}
