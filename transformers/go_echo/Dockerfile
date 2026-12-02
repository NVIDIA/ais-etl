# SPDX-FileCopyrightText: Copyright (c) 2021-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: MIT

# Stage 1: Build the binary
FROM docker.io/library/golang:1.26-alpine AS builder

RUN apk add --no-cache git

WORKDIR /app

COPY src/go.mod src/go.sum ./
RUN go mod download

COPY src/ ./
RUN go build -o echo

# Stage 2: Minimal runtime image
FROM alpine:3.19

WORKDIR /app
COPY --from=builder /app/echo .

EXPOSE 8000

ENTRYPOINT ["./echo", "-l", "0.0.0.0", "-p", "8000"]