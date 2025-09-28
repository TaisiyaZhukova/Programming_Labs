import unittest
import os
import tempfile
import calculator


class TestCalculator(unittest.TestCase):

    def test_division_basic(self):
        """Тест базового деления 1/2 с epsilon=0.099999 (чуть меньше 0.1)"""
        result = calculator.calculate(1, 2, epsilon=0.099999)
        self.assertEqual(result, 0.5)

    def test_division_small_numbers(self):
        """Тест деления 1/1000 с epsilon=0.001"""
        result = calculator.calculate(1, 1000, epsilon=0.001)
        self.assertEqual(result, 0.001)

    def test_division_by_zero(self):
        """Тест деления на ноль"""
        with self.assertRaises(ZeroDivisionError):
            calculator.calculate(1, 0)

    def test_epsilon_out_of_range_low(self):
        """Тест epsilon меньше допустимого диапазона"""
        with self.assertRaises(ValueError):
            calculator.calculate(1, 2, epsilon=10 ** -10)

    def test_epsilon_out_of_range_high(self):
        """Тест epsilon больше допустимого диапазона"""
        with self.assertRaises(ValueError):
            calculator.calculate(1, 2, epsilon=0.2)

    def test_epsilon_boundary_low(self):
        """Тест граничного значения epsilon (нижняя граница)"""
        with self.assertRaises(ValueError):
            calculator.calculate(1, 2, epsilon=10 ** -9)

    def test_epsilon_boundary_high(self):
        """Тест граничного значения epsilon (верхняя граница)"""
        with self.assertRaises(ValueError):
            calculator.calculate(1, 2, epsilon=0.1)

    def test_epsilon_valid(self):
        """Тест корректного значения epsilon"""
        result = calculator.calculate(1, 2, epsilon=0.0001)
        self.assertEqual(result, 0.5)

    def test_float_operands(self):
        """Тест с дробными операндами"""
        result = calculator.calculate(1.5, 0.5)
        self.assertEqual(result, 3.0)


class TestLoadParams(unittest.TestCase):

    def setUp(self):
        """Создание временного файла для тестов"""
        self.temp_dir = tempfile.mkdtemp()

    def create_config_file(self, content):
        """Создает временный конфигурационный файл"""
        config_path = os.path.join(self.temp_dir, 'test_settings.ini')
        with open(config_path, 'w') as f:
            f.write(content)
        return config_path

    def test_load_valid_epsilon(self):
        """Тест загрузки корректного epsilon из файла"""
        config_content = "[settings]\nepsilon = 0.0005\n"
        config_file = self.create_config_file(config_content)

        epsilon = calculator.load_params(config_file)
        self.assertEqual(epsilon, 0.0005)

    def test_load_epsilon_out_of_range(self):
        """Тест загрузки epsilon вне диапазона"""
        config_content = "[settings]\nepsilon = 0.000000001\n"  # 10^-9
        config_file = self.create_config_file(config_content)

        with self.assertRaises(ValueError):
            calculator.load_params(config_file)

    def test_file_not_found(self):
        """Тест ситуации, когда файл не найден"""
        with self.assertRaises(FileNotFoundError):
            calculator.load_params('nonexistent_file.ini')

    def test_invalid_number_format(self):
        """Тест некорректного формата числа в конфигурационном файле"""
        config_content = "[settings]\nepsilon = not_a_number\n"
        config_file = self.create_config_file(config_content)

        with self.assertRaises(ValueError):
            calculator.load_params(config_file)

    def test_missing_section(self):
        """Тест отсутствия секции в конфигурационном файле"""
        config_content = "[other_section]\nepsilon = 0.0001\n"
        config_file = self.create_config_file(config_content)

        with self.assertRaises(ValueError):
            calculator.load_params(config_file)

    def test_missing_epsilon_option(self):
        """Тест отсутствия параметра epsilon в конфигурационном файле"""
        config_content = "[settings]\nother_param = 123\n"
        config_file = self.create_config_file(config_content)

        with self.assertRaises(ValueError):
            calculator.load_params(config_file)

    def test_epsilon_scientific_notation(self):
        """Тест экспоненциальной записи числа"""
        config_content = "[settings]\nepsilon = 1e-5\n"
        config_file = self.create_config_file(config_content)

        epsilon = calculator.load_params(config_file)
        self.assertEqual(epsilon, 0.00001)


if __name__ == '__main__':
    unittest.main()