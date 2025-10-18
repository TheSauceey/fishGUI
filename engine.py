## Suhas Oruganti
## Disc: Stockfish wrapper that works sometimes


import subprocess
import threading

class StockfishEngine:
    def __init__(self, path="./stockfish.exe"):
        self.process = subprocess.Popen( ## cpp pluh
            [path],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            universal_newlines=True,
            bufsize=1
        )
        self.lock = threading.Lock() # prevent conflicting ops

    def send(self, command: str):
        with self.lock:
            self.process.stdin.write(command + "\n")
            self.process.stdin.flush() # send immediately

    def read(self, key: str):
        output = []
        line = ''
        while not line.startswith(key): # should prob use idx exit but whatever
            line = self.process.stdout.readline().strip()
            output.append(line)
        return output

    def get_bestmove15(self, fen):
        self.send(f"position fen {fen}")
        self.send("go depth 15")
        lines = self.read("bestmove")
        return lines[len(lines)-1].split()[1] # return last line