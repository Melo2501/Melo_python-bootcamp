# TODO: Import datetime, Path, and random
import datetime, path, random
from pathlib import Path

# TODO: Build the path to data/attendees.txt next to this file with Path(__file__).parent

folder = Path(__file__).parent
names_file = folder/"data"/"attendees.txt"

# TODO: Read the names, one per line

print(names_file.name)
print(names_file.exists())
names = names_file.read_text().splitlines()
print(names)
# TODO: Pick one random winner
print(random.choice(names))

# TODO: Print "2026-12-16 10:42 Winner: Carla Diaz" with the current date and time

now = datetime.datetime.now()
print(f"{now} Winner:",random.choice(names))
