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
  ```

### Building and Running

To build and start the environment:

```bash
docker compose up -d --build
```

### Accessing the Environment

The container maps port `2222` to SSH port `22`. You can connect via SSH or use a Docker-compatible IDE.

## Internal Structure

- `docker/`: Contains the `Dockerfile`, install scripts, and base configurations.
- `workspace/`: Local directory mapped to `/workspace` inside the container for persisting your work.

## OSTEP Exercises

The following topics are covered in the pre-installed OSTEP code:
- CPU Virtualization (API, Scheduling)
- Memory Virtualization (Intro)
- Concurrency (Threads API, Locks, CVs, Semaphores)
- Persistence/Files (Intro)
- Distributed Systems Intro
