#include <utility>

struct ListNode {
    int value = 0;
    ListNode* next = nullptr;
};

int lengthOfList(ListNode* head) {
    int length = 0;
    while (head) {
        length++;
        head = head->next;
    }
    return length;
}

std::pair<ListNode*, ListNode*> findNodes(ListNode* head,
                                          int numberOfNodesToSkip) {
    ListNode* previousNode = nullptr;
    ListNode* node = head;
    for (int i = 0; i < numberOfNodesToSkip; i++) {
        previousNode = node;
        node = node->next;
    }
    return {previousNode, node};
}

ListNode* rotateList(ListNode* head1, int k) {
    if (!head1) {
        return nullptr;
    }
    int listLength = lengthOfList(head1);
    k = k % listLength;
    if (k == 0) {
        return head1;
    }
    int numberOfNodesToSkip = listLength - k;
    auto [tail1, head2] = findNodes(head1, numberOfNodesToSkip);
    ListNode* tail2 = findNodes(head1, listLength - 1).second;
    tail1->next = nullptr;
    tail2->next = head1;
    return head2;
}
