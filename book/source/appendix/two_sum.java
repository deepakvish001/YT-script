import java.util.HashMap;
import java.util.Map;

class TwoSum {
    static int[] twoSum(int[] numbers, int target) {
        // Create an empty hash map
        Map<Integer, Integer> hashtable = new HashMap<>();
        for (int i = 0; i < numbers.length; i++) {
            int numberOne = numbers[i];
            int numberTwo = target - numberOne;
            if (hashtable.containsKey(numberTwo)) {
                return new int[] {hashtable.get(numberTwo), i};
            } else {
                hashtable.put(numberOne, i);
            }
        }
        return null;  // no pair adds up to target
    }
}
