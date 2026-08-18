from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

file_change_count = 0
recent_files = []

class FileMonitorHandler(FileSystemEventHandler):
    def on_modified(self, event):
        global file_change_count, recent_files
        if not event.is_directory:
            file_change_count += 1
            recent_files.append(event.src_path)

def start_file_monitor(path):
    observer = Observer()
    handler = FileMonitorHandler()
    observer.schedule(handler, path, recursive=True)
    observer.start()
    return observer

def get_file_change_count():
    global file_change_count
    count = file_change_count
    file_change_count = 0
    return count

def get_recent_files():
    global recent_files
    files = list(set(recent_files))
    recent_files.clear()
    return files
