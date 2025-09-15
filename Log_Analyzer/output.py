from collections import defaultdict
from tabulate import tabulate

def count_logs_by_level(logs: list) -> dict:
    """
    Function to calculate the number of log lines filtered by level
    :param logs: list of dictionaries, where every element corresponds to one log line
    :return: dictionary with keys as different log levels and values as number of correspondent log lines
    """
    d = defaultdict(int)
    for log in logs:
        d[log['level']] += 1
    return d

def display_log_counts(counts: defaultdict):
    """
    Function to display the number of log lines filtered by level
    :param counts: dictionary with keys as different log levels and values as number of log lines
    """
    data = list(map(list, counts.items()))
    headers = ["Log level", "Number of logs"]
    print(tabulate(data, headers=headers, tablefmt="grid"))


def filter_logs_by_level(logs: list, level: str) -> list:
    """
    Function to filter logs by level
    :param logs: list of logs
    :param level: level to filter
    :return: list of filtered logs
    """
    filtered_logs = list(filter(lambda log: log["level"] == level, logs))
    return filtered_logs
