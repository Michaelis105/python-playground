class FileSystem:
    def __init__(self):
        self.storage = {}

    def __str__(self):
        return str([ self.storage.items() ]) 

    def file_upload(self, file_name: str, size: int, timestamp: int, ttl: int | None) -> None:
        if file_name in self.storage:
            raise ValueError(f"File '{file_name}' already exists.")
        self.storage[file_name] = { "file_name": file_name, "size": size, "timestamp": timestamp, "expires": None if not ttl else timestamp+ttl }

    def file_get(self, file_name: str, timestamp: int):
        file = self.storage.get(file_name, None)
        return None if self.has_expired(timestamp, file["expires"]) else file["size"]

    def file_copy(self, source: str, destination: str, timestamp: int):
        if source not in self.storage:
            raise ValueError(f"File '{source}' does not exist.")
        file = self.storage[source]
        if self.has_expired(timestamp, file["expires"]):
            raise ValueError(f"File '{source}' has expired.")
        self.storage[destination] = self.storage[source]

    def file_search(self, prefix: str, timestamp: int):
        prefixed = [k for k in self.storage.keys() if k.startswith(prefix)]
        full_prefixed = []
        for k in prefixed:
            file = self.storage[k]
            if self.has_expired(timestamp, file["expires"]):
                continue
            full_prefixed.append(file)
        return sorted(full_prefixed, key=lambda p: (-p["size"], p["file_name"]))[:10]
    
    def has_expired(self, current_timestamp: int, expires_timestamp: int | None):
        if not expires_timestamp:
            return False
        return current_timestamp > expires_timestamp

fs = FileSystem()
fs.file_upload("alex", 3, 0, 4) 
fs.file_upload("alexa", 56, 1, 4)
fs.file_upload("allen", 1, 2, 4)
fs.file_upload("allak", 1, 3, 4)
fs.file_upload("allah", 6777, 4, None)
fs.file_upload("acorn", 2, 5, 4)
fs.file_upload("bob", 1111, 6, 4)
fs.file_upload("cheesecake", 0, 7, 4)
fs.file_upload("dog", 666, 8, 4)
fs.file_upload("echo", 1, 9, 4)
fs.file_upload("fox", 1, 10, 4)
fs.file_upload("gamma", 1, 11, 4)
fs.file_upload("hippo", 1, 12, 4)
#print(fs.file_get("alex", 0))
#print(fs.file_copy("alex", "zebra", 0))
#print(fs)
print(fs.file_search("al", 2000))