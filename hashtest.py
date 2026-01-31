import hashlib

# Simple solution
with open("eng-6.jpg", "rb") as f:
    hash = hashlib.sha256(f.read()).hexdigest()


# General-purpose solution that can process large files
def file_hash(file_path):
    # https://stackoverflow.com/questions/22058048/hashing-a-file-in-python

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as f:
        while True:
            data = f.read(65536) # arbitrary number to reduce RAM usage
            if not data:
                break
            sha256.update(data)
    print("Hash: ", sha256.hexdigest())
    return sha256.hexdigest()

if __name__ == "__main__":
    file_hash("eng-6.jpg")
    file_hash("eng-7.jpg")
    file_hash("eng-6 copy.jpg")