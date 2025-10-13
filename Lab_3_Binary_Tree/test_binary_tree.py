"""
Тесты для модуля binary_tree.py
Запуск: python -m unittest test_binary_tree.py
"""

import unittest
import sys
import os

# Добавляем текущую директорию в путь, чтобы импортировать наш модуль
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from binary_tree import gen_bin_tree


class TestBinaryTree(unittest.TestCase):
    """Тесты для функции gen_bin_tree"""

    def test_default_parameters(self):
        """Тест с параметрами по умолчанию (вариант №7)"""
        tree = gen_bin_tree()

        # Проверяем корень
        self.assertEqual(tree['root'], 7)

        # Проверяем левого потомка (7 * 3 = 21)
        self.assertEqual(tree['left']['root'], 21)

        # Проверяем правого потомка (7 - 4 = 3)
        self.assertEqual(tree['right']['root'], 3)

    def test_height_1(self):
        """Тест с высотой 1 (только корень)"""
        tree = gen_bin_tree(height=1, root=5)

        self.assertEqual(tree['root'], 5)
        self.assertIsNone(tree['left'])
        self.assertIsNone(tree['right'])

    def test_custom_root(self):
        """Тест с пользовательским корнем"""
        tree = gen_bin_tree(height=2, root=10)

        # Проверяем вычисления для варианта №7
        # Левый потомок: 10 * 3 = 30
        # Правый потомок: 10 - 4 = 6
        self.assertEqual(tree['root'], 10)
        self.assertEqual(tree['left']['root'], 30)
        self.assertEqual(tree['right']['root'], 6)

    def test_negative_values(self):
        """Тест с отрицательными значениями (проверка работы с разными числами)"""
        tree = gen_bin_tree(height=2, root=-2)

        # Левый потомок: -2 * 3 = -6
        # Правый потомок: -2 - 4 = -6
        self.assertEqual(tree['root'], -2)
        self.assertEqual(tree['left']['root'], -6)
        self.assertEqual(tree['right']['root'], -6)

    def test_tree_structure(self):
        """Тест структуры дерева (проверяем вложенность)"""
        tree = gen_bin_tree(height=3, root=7)

        # Проверяем корень
        self.assertEqual(tree['root'], 7)

        # Проверяем первый уровень
        self.assertEqual(tree['left']['root'], 21)  # 7 * 3
        self.assertEqual(tree['right']['root'], 3)  # 7 - 4

        # Проверяем второй уровень для левого поддерева
        left_subtree = tree['left']
        self.assertEqual(left_subtree['left']['root'], 63)  # 21 * 3
        self.assertEqual(left_subtree['right']['root'], 17)  # 21 - 4

        # Проверяем второй уровень для правого поддерева
        right_subtree = tree['right']
        self.assertEqual(right_subtree['left']['root'], 9)  # 3 * 3
        self.assertEqual(right_subtree['right']['root'], -1)  # 3 - 4


if __name__ == "__main__":
    unittest.main()