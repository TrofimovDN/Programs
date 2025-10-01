#include <iostream>
#include <vector>
#include <sstream>
#include <cmath>
#include <string>
using namespace std;

struct Node {
    int val;
    Node* left;
    Node* right;
    Node(int v) : val(v), left(nullptr), right(nullptr) {}
};

// Вставка элемента в BST
Node* insert(Node* root, int val) {
    if (!root) return new Node(val);
    if (val < root->val) root->left = insert(root->left, val);
    else root->right = insert(root->right, val);
    return root;
}

// Построение BST из массива чисел
Node* build_bst(const vector<int>& arr) {
    Node* root = nullptr;
    for (int val : arr) {
        root = insert(root, val);
    }
    return root;
}

// Проверка сбалансированности
pair<int, bool> dfs(Node* node) {
    if (!node) return make_pair(0, true);

    pair<int, bool> left = dfs(node->left);
    pair<int, bool> right = dfs(node->right);

    int height = max(left.first, right.first) + 1;
    bool balanced = left.second && right.second && abs(left.first - right.first) <= 1;

    return make_pair(height, balanced);
}

bool isBalanced(Node* root) {
    return dfs(root).second;
}

// Печать дерева боком
void print_tree(Node* node, int level = 0) {
    if (node != nullptr) {
        print_tree(node->right, level + 1);
        cout << string(4 * level, ' ') << node->val << endl;
        print_tree(node->left, level + 1);
    }
}

// Очистка памяти (удаление дерева)
void delete_tree(Node* root) {
    if (!root) return;
    delete_tree(root->left);
    delete_tree(root->right);
    delete root;
}

int main() {
    cout << "Enter the tree elements separated by a space: ";
    string line;
    getline(cin, line);
    stringstream ss(line);

    vector<int> arr;
    int num;
    while (ss >> num) arr.push_back(num);

    Node* root = build_bst(arr);

    cout << "\nTree structure:\n";
    print_tree(root);

    cout << "\nChecking the balance : \n";
    cout << (isBalanced(root) ? "Tree is ABS\n" : "Tree is NOT ABS\n");

    delete_tree(root); // освобождаем память
    return 0;
}
