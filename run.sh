#!/bin/bash

nohup .venv/bin/python bridge.py & 

sleep 5

./build/quantum_proxy_bin