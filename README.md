# CSC331: Operating Systems Environment

This repository contains the containerized environment for CSC331: Operating Systems. It is built on top of Ubuntu 24.04 and provides all necessary tools for system programming and OS research.

## Features

- **Toolchain**: `build-essential`, `gdb`, `valgrind`, `qemu-system-misc`, and `gcc-riscv64-unknown-elf`.
- **GDB Enhancement**: Pre-configured with [PEDA](https://github.com/longld/peda) for better debugging experience.
- **OSTEP Code**: Includes a comprehensive set of exercises and examples from "Operating Systems: Three Easy Pieces" (OSTEP) located at `/home/student/ostep-code` inside the container.

## Getting Started

### Prerequisites

- Docker and Docker Compose installed.
- If using Windows, ensure git is configured to keep `LF` line endings:

```bash
git config --global core.autocrlf false
git clone -b csc331 https://github.com/ngo-classes/the-one-ring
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






