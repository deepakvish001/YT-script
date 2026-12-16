#include <unordered_map>
#include <vector>

std::vector<int> twoSum(const std::vector<int>& numbers,
                        int target) {
    // Create an empty hash map
    std::unordered_map<int, int> hashtable;
    for (int i = 0; i < (int)numbers.size(); i++) {
        int numberOne = numbers[i];
        int numberTwo = target - numberOne;
        if (hashtable.count(numberTwo)) {
            return {hashtable[numberTwo], i};
        } else {
            hashtable[numberOne] = i;
        }
    }
    return {};  // no pair adds up to target
}
