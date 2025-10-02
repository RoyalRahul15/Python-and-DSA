import logging


# Logging setting
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    
    ]
)

logger = logging.getLogger("Arithmetic App")


def add(a,b):
    result = a+b
    logger.info(f"Adding {a} + {b} = {result}")
    return result

def subtract(a,b):
    result = a - b
    logger.info(f"Subtracting {a}- {b} ={result} ")
    return result
    

def multiply(a,b):
    result = a*b
    logger.info(f"Multiplying {a} * {b} = {result}")
    return result

def divide(a,b):
    try:
        result = a/b
        logger.info(f"Dividing {a} / {b}={result}")
        return result
    except ZeroDivisionError:
        logger.error("Divsion by zero error")
        return None

add(10,20)
subtract(10,20)
multiply(10,20)
divide(10,20)
