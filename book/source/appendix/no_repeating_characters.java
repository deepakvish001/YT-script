import java.util.HashMap;
import java.util.Map;

class NoRepeatingCharacters {
    static int lengthOfLongestSubstring(String string) {
        Map<Character, Integer> characterToLastIndex =
            new HashMap<>();
        int maxLength = 0;
        int startIndex = 0;
        for (int endIndex = 0; endIndex < string.length();
             endIndex++) {
            char character = string.charAt(endIndex);
            // Found a duplicate character
            if (characterToLastIndex.containsKey(character)) {
                // Ignore the duplicate character by moving the
                // `startIndex` of substring
                int lastIndex = characterToLastIndex.get(character);
                startIndex = Math.max(startIndex, lastIndex + 1);
            }
            // Track the last index of all encountered characters
            characterToLastIndex.put(character, endIndex);
            maxLength = Math.max(maxLength,
                                 endIndex - startIndex + 1);
        }
        return maxLength;
    }
}
