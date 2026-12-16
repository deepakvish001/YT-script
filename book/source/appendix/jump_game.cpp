#include <algorithm>
#include <vector>

bool jumpGame(const std::vector<int>& numbers) {
    int maxIndex = 0;
    for (int i = 0; i < (int)numbers.size(); i++) {
        if (i > maxIndex) {
            return false;
        }
        int currentMaxIndex = i + numbers[i];
        maxIndex = std::max(maxIndex, currentMaxIndex);
    }
    return true;
}
