import sys
from input import *
from output import *


def main():
    """
    To read the log file, count the number of logs by level, and print the subset of logs for specific level if required
    :required command line argument: log file name
    :optional command line argument: level name to be used for log subsetting
    """
    try:
        #Creating list of dictionaries from the Log file
        content = load_logs(sys.argv[1])
        if content:
            #Displaying level counts in a table
            display_log_counts(count_logs_by_level(content))
        #Treatment of the 'Level' argument of the command line:
        if len(sys.argv) > 2:
            level = sys.argv[2].strip().upper()
            subset = filter_logs_by_level(content, level)
            #Printing filtered logs from the file
            if subset:
                print(f'\n Log details for {level} level:\n')
                for d in subset:
                    print(f'{d['date']} {d['time']} - {d['message']}')
            else:
                print(f'\n No Log details for {level} level:\n')
    except IndexError:
        print('\n Log file name is missing.\n')


if __name__ == '__main__':
    main()



