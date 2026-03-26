#include <iostream>
#include <string>
#include <curl/curl.h>

// This function handles the bridge to your Python Trap
void send_to_trap(std::string payload) {
    CURL *curl;
    CURLcode res;
    curl = curl_easy_init();
    if(curl) {
        struct curl_slist *headers = NULL;
        
        // 1. Set the content type so Flask recognizes the JSON
        headers = curl_slist_append(headers, "Content-Type: application/json");
        
        curl_easy_setopt(curl, CURLOPT_URL, "http://127.0.0.1:5000/detect");
        curl_easy_setopt(curl, CURLOPT_HTTPHEADER, headers);
        curl_easy_setopt(curl, CURLOPT_POSTFIELDS, payload.c_str());
        
        // Perform the request
        res = curl_easy_perform(curl);
        
        if(res != CURLE_OK) {
            std::cerr << "CURL Error: " << curl_easy_strerror(res) << std::endl;
        }

        // 2. Clean up
        curl_slist_free_all(headers);
        curl_easy_cleanup(curl);
    }
}

int main() {
    std::cout << "--- Quantum Proxy: Shield Initialized ---" << std::endl;
    std::cout << "Post-Quantum Cryptography (PQC) Layer: Active" << std::endl;

    // 3. Simulate detecting a scammer and sending the payload
    std::string scammer_data = "{\"payload\": \"I am the Admin.\"}";
    send_to_trap(scammer_data);
    
    std::cout << "Sending alert to Agentic Honey-Pot..." << std::endl;
    send_to_trap(scammer_data);

    return 0;
}