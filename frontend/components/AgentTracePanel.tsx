import type { AgentRun } from "../lib/types";

type AgentTracePanelProps = {
  busy: boolean;
  selectedItemId: string;
  agentRuns: AgentRun[];
  onLoad: () => void;
};

export function AgentTracePanel({ busy, selectedItemId, agentRuns, onLoad }: AgentTracePanelProps) {
  return (
    <aside className="rounded-2xl border border-black/10 bg-white p-4 shadow-sm">
      <h2 className="text-lg font-semibold">5) Agent Trace Panel</h2>
      <p className="mt-1 text-xs text-slate-600">Inspect what each agent produced for the selected item.</p>
      <p className="mt-3 text-xs text-slate-500">Selected item: {selectedItemId || "none"}</p>
      <button
        disabled={!selectedItemId || busy}
        onClick={onLoad}
        className="mt-3 rounded bg-slate-900 px-3 py-2 text-xs font-medium text-white disabled:opacity-50"
      >
        Load agent runs
      </button>
      <div className="mt-4 space-y-2">
        {agentRuns.map((run) => (
          <div key={run.id} className="rounded border border-slate-200 p-2">
            <p className="text-xs font-semibold">{run.agent_name}</p>
            <p className="text-xs text-slate-600">{run.reasoning_summary ?? "No summary"}</p>
            <pre className="mt-1 max-h-24 overflow-auto rounded bg-slate-100 p-2 text-[10px]">
              {JSON.stringify(run.output_snapshot, null, 2)}
            </pre>
          </div>
        ))}
      </div>
    </aside>
  );
}
