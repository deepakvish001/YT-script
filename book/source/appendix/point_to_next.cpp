struct TreeNode {
    int value = 0;
    TreeNode* left = nullptr;
    TreeNode* right = nullptr;
    TreeNode* next = nullptr;
};

TreeNode* pointToNext(TreeNode* root) {
    if (root == nullptr) {
        return nullptr;
    }
    if (root->left == nullptr) {
        return root;
    }
    TreeNode* currentNode = root;
    while (currentNode != nullptr) {
        currentNode->left->next = currentNode->right;
        if (currentNode->next != nullptr) {
            currentNode->right->next = currentNode->next->left;
        }
        currentNode = currentNode->next;
    }
    pointToNext(root->left);
    return root;
}
