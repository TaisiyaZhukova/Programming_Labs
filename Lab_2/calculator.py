import configparser
import os


def calculate(operand1, operand2, epsilon=0.0001):
    """
    Выполняет деление operand1 на operand2 с заданной точностью epsilon.

    Args:
        operand1: первый операнд (целое или дробное число)
        operand2: второй операнд (целое или дробное число)
        epsilon: точность (по умолчанию 0.0001)

    Returns:
        float: результат деления

    Raises:
        ValueError: если epsilon не в диапазоне 10**-9 < epsilon < 10**-1
        ZeroDivisionError: если operand2 равен 0
    """
    # Проверка диапазона epsilon
    if not (1e-9 < epsilon < 1e-1):
        raise ValueError(f"epsilon должен быть в диапазоне 10^-9 < epsilon < 10^-1, получено: {epsilon}")

    # Проверка деления на ноль
    if operand2 == 0:
        raise ZeroDivisionError("Деление на ноль невозможно")

    # Выполнение деления
    result = operand1 / operand2
    return result


def load_params(config_file='settings.ini'):
    """
    Считывает значение точности из конфигурационного файла.

    Args:
        config_file: путь к конфигурационному файлу

    Returns:
        float: значение epsilon из конфигурационного файла

    Raises:
        FileNotFoundError: если файл не найден
        ValueError: если значение epsilon некорректно
    """
    if not os.path.exists(config_file):
        raise FileNotFoundError(f"Конфигурационный файл {config_file} не найден")

    config = configparser.ConfigParser()
    config.read(config_file)

    # Получаем значение epsilon из секции [settings]
    try:
        epsilon_str = config.get('settings', 'epsilon')
        epsilon = float(epsilon_str)
    except configparser.NoSectionError:
        raise ValueError("В конфигурационном файле отсутствует секция [settings]")
    except configparser.NoOptionError:
        raise ValueError("В конфигурационном файле отсутствует параметр 'epsilon'")
    except ValueError:
        raise ValueError(f"Некорректный формат числа epsilon: {epsilon_str}")

    # Проверяем диапазон epsilon
    if not (1e-9 < epsilon < 1e-1):
        raise ValueError(
            f"epsilon из конфигурационного файла должен быть в диапазоне 10^-9 < epsilon < 10^-1, получено: {epsilon}")

    return epsilon