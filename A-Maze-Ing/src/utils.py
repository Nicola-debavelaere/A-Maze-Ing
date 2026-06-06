import os
from typing import Tuple


def clear_screen() -> None:
    """
    Clear the terminal
    """
    os.system("clear")


def load_config(
        file_path: str = "config.txt"
        ) -> Tuple[
            int,
            int,
            Tuple[int, int],
            Tuple[int, int],
            str, bool,
            int | None]:
    """
    Parse the config file for a valid maze

    :param file_path: file to parse
    :type file_path: str
    :return: parsed values
    :rtype: Tuple[int, int, Tuple[int, int],
    Tuple[int, int], str, bool, int | None]
    """
    config = {}
    height = None
    width = None
    entry = None
    end = None
    output_file = None
    perfect = None
    seed = None
    try:
        with open(file_path, "r")as file:
            for line in file:
                if line.startswith("#") or not ("=" in line):
                    continue
                key, value = line.split("=")
                config[key.strip()] = value.strip()
                if key.upper() == "HEIGHT":
                    try:
                        height = int(config["HEIGHT"])
                    except ValueError:
                        raise TypeError("Problem with type height need an int")
                elif key.upper() == "WIDTH":
                    try:
                        width = int(config["WIDTH"])
                    except ValueError:
                        raise TypeError("Problem with type width need an int")
                elif key.upper() == "ENTRY":
                    try:
                        entry = (
                            int(config["ENTRY"].split(",")[0]),
                            int(config["ENTRY"].split(",")[1]))
                    except ValueError:
                        raise TypeError(
                            "Problem with type ENTRY need tuple[int, int]")
                elif key.upper() == "EXIT":
                    try:
                        end = (
                            int(config["EXIT"].split(",")[0]),
                            int(config["EXIT"].split(",")[1]))
                    except ValueError:
                        raise TypeError(
                            "Problem with type EXIT need tuple[int, int]")
                elif key.upper() == "OUTPUT_FILE":
                    try:
                        output_file = str(config["OUTPUT_FILE"])
                    except ValueError:
                        raise TypeError(
                            "Problem with type EXIT need an string")
                elif key.upper() == "PERFECT":
                    try:
                        if config["PERFECT"].lower() == "true":
                            perfect = True
                        elif config["PERFECT"].lower() == "false":
                            perfect = False
                    except ValueError:
                        raise TypeError(
                            "Problem with type EXIT"
                            " need a boolean True or false")
                elif key.upper() == "SEED":
                    try:
                        if (
                            config["SEED"].lower() == "none"
                            or config["SEED"] == ""
                        ):
                            seed = None
                        else:
                            seed = int(config["SEED"])
                    except ValueError:
                        raise TypeError(
                            "Problem with type seed is none or int")
            if (
                height is None
                or width is None
                or entry is None
                or end is None
                or output_file is None
                or perfect is None
            ):
                raise TypeError(
                    "in the config file | some params are wrong")
    except FileNotFoundError:
        clear_screen()
        print("No config.txt found")
        quit()
    except PermissionError:
        clear_screen()
        print("Permission needed to read file")
        quit()
    except Exception:
        clear_screen()
        print(
            "You need to put a config"
            " file with :\nHEIGHT=int\nWIDTH=int\n"
            "ENTRY=int, int\nEXIT=int, int\n"
            "OUTPUT_FILE=<example.txt>\nPERFECT=bool\n"
            "SEED=int #optionnal")
        quit()
    return (height, width, entry, end, output_file, perfect, seed)
