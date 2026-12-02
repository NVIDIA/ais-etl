# SPDX-FileCopyrightText: Copyright (c) 2020-2025 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: MIT

TAG ?= latest
REGISTRY_URL ?= docker.io/aistorage

all: build push

build:
	docker build --no-cache -t $(REGISTRY_URL)/transformer_hello_world:$(TAG) .

push:
	docker push $(REGISTRY_URL)/transformer_hello_world:$(TAG)
