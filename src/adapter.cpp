#include "qpu_adapter.hpp"

namespace qpu_adapter {

McpReply quantumlib_metadata(const std::string& repository) {
  return call_qpu_tool("quantumlib", "{\"repository\":\"" + repository + "\",\"documentation\":true}");
}

McpReply run_model_probe() {
  return call_qpu_tool("algorithm", "{\"name\":\"gottesman_knill\"}");
}

}  // namespace qpu_adapter
