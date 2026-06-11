from datetime import datetime
from sys import argv
from os import mkdir, chdir

filename = ""
directories = []

if "-f" in argv:
    index = 0

    # FIXME
    # I suggest directly iterating the 'argv' list, because the current execution is neither readable nor efficient. For example:
    # for arg in argv:
    #     ...
    for _ in range(len(argv) - 1):
        index += 1
        if argv[_: _ + 1] == ["-f"]:
            break

    filename = argv[index]

    # NOTE: to avoid repeating the code, use functions
    if "-d" in argv:
        index2 = 0

        for _ in range(len(argv) - 1):
            index2 += 1
            if argv[_: _ + 1] == ["-d"]:
                break

        directories = argv[index2:index - 1]
else:
    filename = "file.txt"

    if "-d" in argv:
        index = 0

        for _ in range(len(argv) - 1):
            index += 1
            if argv[_: _ + 1] == ["-d"]:
                break

        directories = argv[index:len(argv)]

# FIXME: use standard formatting for dates and times. For instance, '%Y-%d-%m %H:%M:%S'
file_data = [datetime.today().strftime('%Y-%d-%m %H:%M:%S'), "\n"]

while True:
    line = input("Enter content line: ")
    if line == "exit":  # NOTE: exit line should be 'stop', according to the task
        break
    # FIXME: include a new line separator in the list to improve the readability of the file contents
    file_data.extend([line])

for directory in directories:
    try:
        mkdir(directory)
    except Exception:
        # NOTE: handling exceptions silently like this is probably fine for such a case, but for most complex systems, it is not recommended
        pass
    # FIXME
    # I suggest moving this line to the 'try' block. You cannot change directory if it doesn't exist, so an unhandled error will occur
    chdir(directory)

# FIXME
# Change the mode in which files are opened ('w' -> 'a') to append new content if the file exists.
# Also, include a new line separator to divide content blocks
with open(filename, "a") as f:
    f.writelines(file_data)  # NOTE: it is recommended to use try/except for any I/O operations
