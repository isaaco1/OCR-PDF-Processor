from pathlib import Path


class LogManager:
    def __init__(self, log_file='logs/processed_files.csv'):
        self.log_file = log_file
        self.ensure_log_file_exists()

    def ensure_log_file_exists(self):
        log_path = Path(self.log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        if not log_path.exists():
            with open(self.log_file, 'w') as f:
                f.write('filename,timestamp,status\n')  # CSV header

    def log_entry(self, filename, status):
        from datetime import datetime
        timestamp = datetime.now().isoformat()
        with open(self.log_file, 'a') as f:
            f.write(f'{filename},{timestamp},{status}\n')

    def load_logs(self):
        logs = []
        try:
            with open(self.log_file, 'r') as f:
                next(f)  # Skip header
                for line in f:
                    logs.append(line.strip().split(','))
        except FileNotFoundError:
            pass
        return logs

    def clear_logs(self):
        with open(self.log_file, 'w') as f:
            f.write('filename,timestamp,status\n')  # Reset with header