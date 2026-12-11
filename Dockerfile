# Step 1: Select Ubuntu as the base image
FROM ubuntu:24.04

# Step 2: Install application dependencies

RUN apt-get update && apt-get install -y --no-install-recommends \
    bash \
    fortune-mod \
    fortunes-min \
    cowsay \
    netcat-openbsd \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Step 3: Add games utilities to PATH
ENV PATH="/usr/games:${PATH}"

# Step 4: Set the working directory
WORKDIR /app

# Step 5: Copy application script into container
COPY wisecow.sh /app/wisecow.sh

# Step 6: Provide executable permissions
RUN chmod +x /app/wisecow.sh

# Step 7: Document application port
EXPOSE 4499

# Step 8: Start the application
CMD ["./wisecow.sh"]

