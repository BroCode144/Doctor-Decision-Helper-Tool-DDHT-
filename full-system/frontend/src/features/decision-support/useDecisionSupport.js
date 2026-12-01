import { api } from "../../lib/api";
import { useApi } from "../../hooks/useApi";

/** True when the backend has the optional Decision Support module switched on. */
export function useDecisionSupportEnabled() {
  const { data, error } = useApi(() => api.get("/decision-support/status"), []);
  return !error && !!data?.enabled;
}
