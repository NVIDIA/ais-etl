# SPDX-FileCopyrightText: Copyright (c) 2023-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: MIT

# Stage 1: Build the binary
FROM docker.io/library/golang:1.26-alpine AS builder

RUN apk add --no-cache git

WORKDIR /app

COPY src/go.mod src/go.sum ./
RUN go mod download

COPY src/ ./
RUN go build -o hello_world

# Stage 2: Minimal runtime image
FROM alpine:3.19

WORKDIR /app
COPY --from=builder /app/hello_world .

EXPOSE 80
ENTRYPOINT ["./hello_world", "-l", "0.0.0.0", "-p", "8000"]