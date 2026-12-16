#include <algorithm>
#include <string>
#include <unordered_map>

int lengthOfLongestSubstring(const std::string& string) {
    std::unordered_map<char, int> characterToLastIndex;
    int maxLength = 0;
    int startIndex = 0;
    for (int endIndex = 0; endIndex < (int)string.size();
         endIndex++) {
        char character = string[endIndex];
        // Found a duplicate character
        if (characterToLastIndex.count(character)) {
            // Ignore the duplicate character by moving the
            // `startIndex` of substring
            int lastIndex = characterToLastIndex[character];
            startIndex = std::max(startIndex, lastIndex + 1);
        }
        // Track the last index of all encountered characters
        characterToLastIndex[character] = endIndex;
        maxLength = std::max(maxLength, endIndex - startIndex + 1);
    }
    return maxLength;
}
