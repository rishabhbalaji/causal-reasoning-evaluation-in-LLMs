FROM nvidia/cuda:12.1.1-runtime-ubuntu22.04

# Set non-interactive mode for apt
ARG DEBIAN_FRONTEND=noninteractive

ENV TZ=Etc/UTC

# Deadsnakes for Python 3.12
RUN apt-get update && apt-get install -y software-properties-common \
    && add-apt-repository ppa:deadsnakes/ppa \
    && apt-get update

# System dependencies (no distutils/pip debs for 3.12)
RUN apt-get update && apt-get install -y \
    python3.12 \
    python3.12-dev \
    python3.12-venv \
    git \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace
COPY . /workspace

# Create venv
RUN python3.12 -m venv /opt/venv

# Install pip into this Python (since python3.12-pip doesn't exist)
RUN curl -sS https://bootstrap.pypa.io/get-pip.py | /opt/venv/bin/python

# Upgrade tooling
RUN /opt/venv/bin/pip install --upgrade pip wheel
RUN /opt/venv/bin/pip install pytest pylama black isort "setuptools<70"

# Install your project
RUN /opt/venv/bin/pip install -e .

# Activate globally
ENV PATH="/opt/venv/bin:$PATH"
ENV VIRTUAL_ENV="/opt/venv"

CMD ["bash"]
