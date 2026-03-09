from collections import deque

# Step 1: Initialize the queue and stack
application_inbox = deque()
processed_history = []

# Step 2: Ingest messy startup names
startup_names = [" TechCorp ", "bio-gen ", "  NanoSoft", "Green_AI "]

for name in startup_names:
    cleaned_name = name.strip().lower()
    application_inbox.append(cleaned_name)

# Step 3: Process applications using FIFO
while application_inbox:
    name = application_inbox.popleft()
    print("Approving:", name)
    
    # Push processed name to stack
    processed_history.append(name)

# Step 4: Undo the last approval using LIFO
last_processed = processed_history.pop()
print("Reverting approval for:", last_processed)