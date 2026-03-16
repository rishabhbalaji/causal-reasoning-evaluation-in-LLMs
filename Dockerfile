# Base image: pinned CUDA + OS
FROM nvidia/cuda:12.6.3-cudnn-devel-ubuntu24.04

# Prevent interactive prompts
ENV DEBIAN_FRONTEND=noninteractive

# System dependencies (all in one layer)
RUN apt-get update && apt-get install -y \
    git \
    build-essential \
    cmake \
    python3 \
    python3-dev \
    python3-pip \
    python3-venv \
    curl \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Set workspace
WORKDIR /workspace

# Create venv and activate for all subsequent RUN/CMD
RUN python3 -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# Install Python deps
RUN pip install --no-cache-dir \
    numpy \
    pandas \
    tqdm \
    pyyaml

# Default command (override later)
CMD ["/bin/bash"]
