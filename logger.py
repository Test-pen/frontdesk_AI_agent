from termcolor import colored


def debug(message):
    print(colored(f"DEBUG:\t{message}", "yellow"))


def info(message):
    print(colored(f"INFO:\t{message}", "blue"))


red = lambda message: colored(message, "red")
blue = lambda message: colored(message, "blue")
green = lambda message: colored(message, "green")
yellow = lambda message: colored(message, "yellow")
