
def parse_log_line(line: str) -> dict:
    """
    Function to parse a line from the log.
    :param line: Log line to parse.
    :return: Dictionary with log information.
    """
    line_list = [item for item in line.split()]
    message = ' '.join(line_list[3:len(line_list)])
    line_list1 = line_list[:3] + [message]
    keys_list = ("date", "time", "level", "message")
    return dict(zip(keys_list, line_list1))


def load_logs(file_path: str) -> list:
    """
    Function to read log file
    :param file_path: path to log file
    :return: list of dictionaries with log information
    """
    try:
        with open(file_path, "r", encoding='utf-8') as f:
            log = []
            for line in f:
                log.append(parse_log_line(line))
        return log
    except FileNotFoundError:
        print(f"\nFile not found at {file_path}\n")
        quit()
    except IOError as e:
        print(f"\nError reading file {file_path}: {e}\n")
        quit()


