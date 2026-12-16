import java.util.ArrayList;
import java.util.List;

class MissingNumbers {
    static List<Integer> findMissingNumbers(int[] numbers) {
        int i = 0;
        while (i < numbers.length) {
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
        List<Integer> missingNumbers = new ArrayList<>();
        for (i = 0; i < numbers.length; i++) {
            int currentNumber = numbers[i];
            if (currentNumber != i + 1) {
                missingNumbers.add(i + 1);
            }
        }
        return missingNumbers;
    }
}
