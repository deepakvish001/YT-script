class JumpGame {
    static boolean jumpGame(int[] numbers) {
        int maxIndex = 0;
        for (int i = 0; i < numbers.length; i++) {
            if (i > maxIndex) {
                return false;
            }
            int currentMaxIndex = i + numbers[i];
            maxIndex = Math.max(maxIndex, currentMaxIndex);
        }
        return true;
    }
}
