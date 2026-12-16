class ListNode {
    int value;
    ListNode next;

    ListNode(int value, ListNode next) {
        this.value = value;
        this.next = next;
    }
}

class RotateList {
    record NodePair(ListNode previousNode, ListNode node) {}

    static int lengthOfList(ListNode head) {
        int length = 0;
        while (head != null) {
            length++;
            head = head.next;
        }
        return length;
    }

    static NodePair findNodes(ListNode head,
                              int numberOfNodesToSkip) {
        ListNode previousNode = null;
        ListNode node = head;
        for (int i = 0; i < numberOfNodesToSkip; i++) {
            previousNode = node;
            node = node.next;
        }
        return new NodePair(previousNode, node);
    }

    static ListNode rotateList(ListNode head1, int k) {
        if (head1 == null) {
            return null;
        }
        int listLength = lengthOfList(head1);
        k = k % listLength;
        if (k == 0) {
            return head1;
        }
        int numberOfNodesToSkip = listLength - k;
        NodePair nodes = findNodes(head1, numberOfNodesToSkip);
        ListNode tail1 = nodes.previousNode();
        ListNode head2 = nodes.node();
        ListNode tail2 = findNodes(head1, listLength - 1).node();
        tail1.next = null;
        tail2.next = head1;
        return head2;
    }
}
