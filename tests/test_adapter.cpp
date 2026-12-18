#include "qpu_adapter.hpp"
#include <cassert>
#include <iostream>

int main() {
  auto meta = qpu_adapter::quantumlib_metadata("Stim");
  assert(meta.http_status == 200);
  assert(meta.data_json.find("\"name\":\"Stim\"") != std::string::npos);
  assert(meta.data_json.find("\"sealed\":true") != std::string::npos);

  auto probe = qpu_adapter::run_model_probe();
  assert(probe.http_status == 200);
  assert(probe.data_json.find("\"name\":\"gottesman_knill\"") != std::string::npos);
  assert(probe.data_json.find("\"classical\":true") != std::string::npos);

  auto steane = qpu_adapter::call_qpu_tool("algorithm", "{\"name\":\"steane\"}");
  assert(steane.http_status == 200);
  assert(steane.data_json.find("\"corrected\":14") != std::string::npos);

  auto qec = qpu_adapter::call_qpu_tool("quantum-error-correction", "{\"code\":\"bit_flip\",\"channel\":\"bit_flip\",\"sweep\":[0.01,0.1]}");
  assert(qec.http_status == 200);
  assert(qec.data_json.find("\"sweep\":[") != std::string::npos);

  std::cout << "Stim C++ adapter full checks passed (" << qpu_adapter::kAdapterVersion << ")\n";
  return 0;
}
