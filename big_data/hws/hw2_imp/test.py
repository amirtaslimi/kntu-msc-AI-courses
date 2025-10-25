def mapper():
    for line in sport.txt:
        line = line.strip()  # Strip to remove leading/trailing whitespace
        # Skip header
        if line.startswith("id,joined,likes"):
            continue
        fields = line.split(",")
        if len(fields) >= 3:
            person_id = fields[0]
            likes = fields[2].strip("{}").split(", ")
            if len(likes) == 4:
                print(f"{person_id}\t{str(len(likes))}")

if __name__ == "__main__":
    mapper()