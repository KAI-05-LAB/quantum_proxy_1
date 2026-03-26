cmake_minimum_required(VERSION 3.10)
project(QuantumProxy)

# 1. Find the packages
set(OPENSSL_ROOT_DIR "/usr")
find_package(OpenSSL REQUIRED)

add_executable(quantum_proxy_bin main.cpp)

include_directories(/nix/store/9bl93lblpg75hbn7hkdiib71gxas7y2x-curl-8.4.0-dev/include)
# 2. Modern linking: This handles both headers and library paths automatically
target_link_libraries(quantum_proxy_bin PRIVATE OpenSSL::SSL OpenSSL::Crypto /nix/store/6anshb468jz486mc9dghwprk8svw9g6k-curl-8.4.0/lib/libcurl.so)
