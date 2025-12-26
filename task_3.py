class AVLNode:
    def __init__(self, key):
        self.key = key
        self.height = 1
        self.left = None
        self.right = None

    def __str__(self, level=0, prefix="Root: "):
        ret = "\t" * level + prefix + str(self.key) + "\n"
        if self.left:
            ret += self.left.__str__(level + 1, "L--- ")
        if self.right:
            ret += self.right.__str__(level + 1, "R--- ")
        return ret


def get_height(node):
    if not node:
        return 0
    return node.height


def get_balance(node):
    if not node:
        return 0
    return get_height(node.left) - get_height(node.right)


def left_rotate(z):
    y = z.right
    T2 = y.left

    # Поворот
    y.left = z
    z.right = T2

    # Оновлення висот
    z.height = 1 + max(get_height(z.left), get_height(z.right))
    y.height = 1 + max(get_height(y.left), get_height(y.right))

    return y


def right_rotate(y):
    x = y.left
    T3 = x.right

    # Поворот
    x.right = y
    y.left = T3

    # Оновлення висот
    y.height = 1 + max(get_height(y.left), get_height(y.right))
    x.height = 1 + max(get_height(x.left), get_height(x.right))

    return x


def min_value_node(node):
    """Повертає вузол з мінімальним ключем у дереві."""
    current = node
    if current is None:
        return None

    while current.left is not None:
        current = current.left

    return current


def insert(root, key):
    # Звичайна вставка в BST
    if not root:
        return AVLNode(key)

    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    else:
        # Дублікати не вставляємо
        return root

    # Оновлюємо висоту вузла
    root.height = 1 + max(get_height(root.left), get_height(root.right))

    # Рахуємо баланс-фактор
    balance = get_balance(root)

    # Лівий-лівий випадок
    if balance > 1 and key < root.left.key:
        return right_rotate(root)

    # Лівий-правий випадок
    if balance > 1 and key > root.left.key:
        root.left = left_rotate(root.left)
        return right_rotate(root)

    # Правий-правий випадок
    if balance < -1 and key > root.right.key:
        return left_rotate(root)

    # Правий-лівий випадок
    if balance < -1 and key < root.right.key:
        root.right = right_rotate(root.right)
        return left_rotate(root)

    return root


def delete_node(root, key):
    if not root:
        return root

    # Звичайне видалення в BST
    if key < root.key:
        root.left = delete_node(root.left, key)
    elif key > root.key:
        root.right = delete_node(root.right, key)
    else:
        # Вузол з 0 або 1 дитиною
        if root.left is None:
            temp = root.right
            root = None
            return temp
        elif root.right is None:
            temp = root.left
            root = None
            return temp

        # Вузол з 2 дітьми — беремо мінімальний у правому піддереві
        temp = min_value_node(root.right)
        root.key = temp.key
        root.right = delete_node(root.right, temp.key)

    if root is None:
        return root

    # Оновлення висоти
    root.height = 1 + max(get_height(root.left), get_height(root.right))

    # Перевірка балансу
    balance = get_balance(root)

    # Лівий-лівий
    if balance > 1 and get_balance(root.left) >= 0:
        return right_rotate(root)

    # Лівий-правий
    if balance > 1 and get_balance(root.left) < 0:
        root.left = left_rotate(root.left)
        return right_rotate(root)

    # Правий-правий
    if balance < -1 and get_balance(root.right) <= 0:
        return left_rotate(root)

    # Правий-лівий
    if balance < -1 and get_balance(root.right) > 0:
        root.right = right_rotate(root.right)
        return left_rotate(root)

    return root


def sum_tree(node):
    """
    Повертає суму всіх ключів у AVL / BST-дереві.
    Рекурсивний обхід: корінь + ліве + праве піддерево.
    """
    if node is None:
        return 0
    return node.key + sum_tree(node.left) + sum_tree(node.right)


# Демонстрація роботи


if __name__ == "__main__":
    root = None
    keys = [10, 20, 30, 25, 28, 27, -1]

    print("=== Вставка елементів ===")
    for key in keys:
        root = insert(root, key)
        print("Вставлено:", key)
        print("AVL-Дерево:")
        print(root)

    # Рахуємо суму всіх значень
    total_sum = sum_tree(root)
    print("Сума всіх ключів у дереві:", total_sum)

    # Для прикладу — видалимо пару елементів
    keys_to_delete = [10, 27]
    print("\n=== Видалення елементів ===")
    for key in keys_to_delete:
        root = delete_node(root, key)
        print("Видалено:", key)
        print("AVL-Дерево:")
        print(root)

    # Сума після видалень
    total_sum_after = sum_tree(root)
    print("Сума всіх ключів у дереві після видалень:", total_sum_after)
