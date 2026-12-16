class TreeNode {
    int value;
    TreeNode left;
    TreeNode right;
    TreeNode next;

    TreeNode(int value) {
        this.value = value;
    }
}

class PointToNext {
    static TreeNode pointToNext(TreeNode root) {
        if (root == null) {
            return null;
        }
        if (root.left == null) {
            return root;
        }
        TreeNode currentNode = root;
        while (currentNode != null) {
            currentNode.left.next = currentNode.right;
            if (currentNode.next != null) {
                currentNode.right.next = currentNode.next.left;
            }
            currentNode = currentNode.next;
        }
        pointToNext(root.left);
        return root;
    }
}
