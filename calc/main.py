from calc.logger_setup import setup_logging
from  pathlib import Path
import logging
import calc.calc as cl
BASE_DIR=Path(__file__).parent.parent
CONFIG_PATH = BASE_DIR / "log.txt"

setup_logging(CONFIG_PATH)

logging.info("Запуск программы...")
while True:
    try:
        line=input("Ввод(Y-для выхода): ")
        if line=="Y":
            logging.info("Завершаем работу...")
            break
        a_str,op,b_str=line.split()
        cl.check_op(op)   
        res=cl.calculator(float(a_str),op,float(b_str))   
    except ValueError:
        logging.exception("Некорректный ввод")
        print("Некорретный ввод, смотрите логи!")
    except ZeroDivisionError:
        logging.exception(f"{a_str} не делится на 0")
        print("На 0 делить нельзя, смотрите логи!")
    except cl.InvalidOPError:
        logging.exception(f"Неверная операция: {op}")
        print("Неверная операция, смотрите логи!")
    else:
        print(f"Результат вычисления {float(a_str)} {op} {float(b_str)} = {res}")
        logging.info(f"Результат вычисления {float(a_str)} {op} {float(b_str)} = {res}")