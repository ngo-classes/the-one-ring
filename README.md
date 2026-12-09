# CSC418: Modern Web Applications Using Server-Side Technologies

This repository contains the containerized environment for CSC418: Modern Web Applications Using Server-Side Technologies. 

## Features

- **Toolchain**: 

## Getting Started

### Prerequisites

- Docker and Docker Compose installed.
- If using Windows, ensure git is configured to keep `LF` line endings:

```bash
git config --global core.autocrlf false
git clone -b csc418 https://github.com/ngo-classes/the-one-ring
cd the-one-ring
```

### Building and Running

To build and start the environment:

```bash
docker compose up -d --build
```


## Internal Structure

- `docker/`: Contains the `Dockerfile`, install scripts, and base configurations.
- `workspace/`: Local directory mapped to `/workspace` inside the container for persisting your work.





